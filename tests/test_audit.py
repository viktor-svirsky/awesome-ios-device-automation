import contextlib
import datetime
import io
import pathlib
import sys
import unittest

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent / "scripts"))
import audit  # noqa: E402

NOW = datetime.datetime(2026, 12, 15, tzinfo=datetime.timezone.utc)

README = """
# Awesome
- [Contents](#contents)
- [A](https://github.com/owner/a) - Fine.
- [B](https://github.com/owner/b/) - Trailing slash.
- [Guide](https://github.com/owner/a/blob/main/docs/x.md) - Same repo, deeper link.
- [C](https://github.com/owner/c/tree/v2) - A maintained branch.
- [Docs](https://example.com/docs) - Not GitHub.
[![Awesome](https://awesome.re/badge.svg)](https://awesome.re)
"""


def repo(full_name, committed="2026-12-01T00:00:00Z", archived=False):
    return {"full_name": full_name, "last_commit": committed, "archived": archived}


class LinksTest(unittest.TestCase):
    def test_collects_each_repo_once_and_other_links_separately(self):
        repos, urls = audit.links(README)
        self.assertEqual(repos, [("owner/a", None), ("owner/b", None), ("owner/c", "v2")])
        self.assertEqual(urls, ["https://example.com/docs"])


class AuditTest(unittest.TestCase):
    def run_audit(self, repos, statuses=None):
        repos = {"owner/c@v2": repo("owner/c"), **repos}

        def get_repo(name, branch):
            return repos.get(f"{name}@{branch}" if branch else name)

        def get_status(url):
            return (statuses or {}).get(url, 200)

        return audit.audit(README, get_repo, get_status, NOW)

    def test_healthy_list_has_no_problems(self):
        problems = self.run_audit({"owner/a": repo("owner/a"), "owner/b": repo("owner/b")})
        self.assertEqual(problems, [])

    def test_reports_missing_archived_moved_stale_and_broken(self):
        problems = self.run_audit(
            {
                "owner/a": repo("owner/a", archived=True),
                "owner/b": repo("newowner/b", committed="2025-11-01T00:00:00Z"),
            },
            {"https://example.com/docs": 404},
        )
        self.assertEqual(
            problems,
            [
                "owner/a: archived",
                "owner/b: moved to newowner/b",
                "owner/b: no commit since 2025-11-01",
                "https://example.com/docs: HTTP 404",
            ],
        )

    def test_reports_repo_that_no_longer_exists(self):
        problems = self.run_audit({"owner/a": repo("owner/a")})
        self.assertEqual(problems, ["owner/b: not found"])

    def test_owner_case_change_is_not_a_move(self):
        problems = self.run_audit({"owner/a": repo("Owner/A"), "owner/b": repo("owner/b")})
        self.assertEqual(problems, [])


GUIDE = """
See [the list](../README.md), [Apple](https://ok.example/doc), [gone](https://bad.example) and [a section](#setup).
A [missing page](missing.md) and [the list again](../README.md#contents).

```sh
curl http://192.168.1.20:8100/status
echo "[not a link](https://in-code.example)"
```
"""


class DocsTest(unittest.TestCase):
    def test_reports_broken_links_in_guides_but_not_in_code_blocks(self):
        healthy = {name: repo(name) for name in ("owner/a", "owner/b", "owner/c")}
        checked = []

        def get_status(url):
            checked.append(url)
            return 404 if url == "https://bad.example" else 200

        problems = audit.audit(
            README,
            lambda name, branch: healthy.get(name),
            get_status,
            NOW,
            docs=[("docs/guide.md", GUIDE)],
            exists=lambda path: path == "README.md",
        )
        self.assertEqual(
            problems,
            ["docs/guide.md: https://bad.example: HTTP 404", "docs/guide.md: missing.md: no such file"],
        )
        self.assertNotIn("https://in-code.example", checked)


class MainTest(unittest.TestCase):
    def run_main(self, get_repo):
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            code = audit.main(README, get_repo, lambda url: 200, NOW)
        return code, out.getvalue()

    def test_exit_code_says_healthy_or_problems(self):
        healthy = {name: repo(name) for name in ("owner/a", "owner/b", "owner/c")}
        self.assertEqual(self.run_main(lambda name, branch: healthy.get(name))[0], 0)
        del healthy["owner/b"]
        code, out = self.run_main(lambda name, branch: healthy.get(name))
        self.assertEqual((code, out), (1, "owner/b: not found\n"))

    def test_an_audit_that_cannot_finish_is_not_reported_as_problems(self):
        def rate_limited(name, branch):
            raise RuntimeError("HTTP 403 rate limit")

        code, out = self.run_main(rate_limited)
        self.assertEqual(code, 2)
        self.assertIn("rate limit", out)


class ReadmeTest(unittest.TestCase):
    def test_no_repo_is_listed_twice(self):
        text = (pathlib.Path(__file__).resolve().parent.parent / "README.md").read_text()
        repos, _ = audit.links(text)
        lowered = [name.lower() for name, _ in repos]
        self.assertEqual(len(lowered), len(set(lowered)), "a repo is listed twice")


if __name__ == "__main__":
    unittest.main()
