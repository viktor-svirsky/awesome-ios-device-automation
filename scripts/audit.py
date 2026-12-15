#!/usr/bin/env python3
"""Check every entry in README.md: GitHub repos must exist, not be archived or
moved, and have a commit on their default branch in the last year; other links
must answer without an HTTP error. Prints one line per problem and exits 1 if
there are any, or 2 if the audit itself could not finish."""

import datetime
import http.client
import json
import os
import pathlib
import posixpath
import re
import sys
import time
import urllib.error
import urllib.request

STALE_AFTER = datetime.timedelta(days=365)
ENTRY = re.compile(r"^\s*- \[[^\]]+\]\((?P<url>[^)\s]+)\)", re.MULTILINE)
LINK = re.compile(r"\[[^\]]*\]\((?P<url>[^)\s]+)\)")
CODE_BLOCK = re.compile(r"^```.*?^```", re.MULTILINE | re.DOTALL)
GITHUB_REPO = re.compile(
    r"^https://github\.com/(?P<owner>[\w.-]+)/(?P<name>[\w.-]+)(?:/tree/(?P<branch>[\w.-]+)/?$)?"
)


def links(markdown):
    """Return (repos, urls) from the list entries: GitHub repos as
    (owner/name, branch), branch set only for a /tree/<branch> link, each repo
    once in order of appearance; and every other http(s) link."""
    repos, urls = [], []
    for match in ENTRY.finditer(markdown):
        url = match.group("url")
        github = GITHUB_REPO.match(url)
        if github:
            name = f"{github['owner']}/{github['name']}"
            if name not in (listed for listed, _ in repos):
                repos.append((name, github["branch"]))
        elif url.startswith(("http://", "https://")) and url not in urls:
            urls.append(url)
    return repos, urls


def doc_links(markdown):
    """Every markdown link outside code blocks, in order, each once."""
    found = []
    for match in LINK.finditer(CODE_BLOCK.sub("", markdown)):
        if match["url"] not in found:
            found.append(match["url"])
    return found


def audit(markdown, get_repo, get_status, now, docs=(), exists=os.path.exists):
    """docs is a list of (path, markdown) for guides, whose links are checked
    too: web links by status, relative links by exists(path from the repo root).
    get_repo(owner/name, branch) returns {full_name, archived, last_commit},
    last_commit being on the given branch or else the default one, or None if
    the repo doesn't exist; get_status(url) returns the final HTTP status (0 if the
    host can't be reached)."""
    problems = []
    repos, urls = links(markdown)
    for name, branch in repos:
        info = get_repo(name, branch)
        if info is None:
            problems.append(f"{name}: not found")
            continue
        if info["archived"]:
            problems.append(f"{name}: archived")
        if info["full_name"].lower() != name.lower():
            problems.append(f"{name}: moved to {info['full_name']}")
        # pushed_at moves with a push to any branch, so it can hide an abandoned default branch.
        committed = datetime.datetime.fromisoformat(info["last_commit"].replace("Z", "+00:00"))
        if now - committed > STALE_AFTER:
            problems.append(f"{name}: no commit since {committed.date()}")
    for url in urls:
        status = get_status(url)
        if status == 0:
            problems.append(f"{url}: unreachable")
        elif status >= 400:
            problems.append(f"{url}: HTTP {status}")
    for path, text in docs:
        for url in doc_links(text):
            if url.startswith("#"):
                continue
            if url.startswith(("http://", "https://")):
                status = get_status(url)
                if status == 0:
                    problems.append(f"{path}: {url}: unreachable")
                elif status >= 400:
                    problems.append(f"{path}: {url}: HTTP {status}")
                continue
            target = posixpath.normpath(posixpath.join(posixpath.dirname(path), url.split("#")[0]))
            if not exists(target):
                problems.append(f"{path}: {url}: no such file")
    return problems


def github_api(path):
    request = urllib.request.Request(
        f"https://api.github.com/{path}",
        headers={"Accept": "application/vnd.github+json", "User-Agent": "awesome-list-audit"},
    )
    token = os.environ.get("GITHUB_TOKEN")
    if token:
        request.add_header("Authorization", f"Bearer {token}")
    with urllib.request.urlopen(request, timeout=30) as response:
        return json.load(response)


def github_repo(name, branch=None):
    try:
        info = github_api(f"repos/{name}")
    except urllib.error.HTTPError as error:
        if error.code == 404:
            return None
        raise
    branch = github_api(f"repos/{info['full_name']}/commits/{branch or info['default_branch']}")
    return {
        "full_name": info["full_name"],
        "archived": info["archived"],
        "last_commit": branch["commit"]["committer"]["date"],
    }


def http_status(url, attempts=3):
    """Final HTTP status of a GET, or 0 if the host can't be reached. Retries
    server errors, rate limits and dropped connections, so one blip doesn't
    fail a pull request."""
    # Some sites refuse requests without a browser-like User-Agent.
    request = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (awesome-list-audit)"})
    for attempt in range(attempts):
        try:
            with urllib.request.urlopen(request, timeout=30) as response:
                status = response.status
        except urllib.error.HTTPError as error:
            status = error.code
        except (OSError, http.client.HTTPException):
            status = 0
        if status not in (0, 429) and status < 500:
            return status
        if attempt + 1 < attempts:
            time.sleep(5 * (attempt + 1))
    return status


def main(markdown, get_repo, get_status, now, docs=(), exists=os.path.exists):
    try:
        problems = audit(markdown, get_repo, get_status, now, docs, exists)
    except Exception as error:  # noqa: BLE001 - any failure means "couldn't check", not "found problems"
        print(f"The audit could not finish: {error!r}")
        return 2
    for problem in problems:
        print(problem)
    if not problems:
        print("All entries are healthy.")
    return 1 if problems else 0


if __name__ == "__main__":
    root = pathlib.Path(__file__).resolve().parent.parent
    docs = [(str(p.relative_to(root)), p.read_text()) for p in sorted(root.glob("docs/**/*.md"))]
    now = datetime.datetime.now(datetime.timezone.utc)
    sys.exit(main((root / "README.md").read_text(), github_repo, http_status, now, docs, lambda path: (root / path).exists()))
