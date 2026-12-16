# Contributing

Pull requests are welcome. Please read this first: the list stays short on purpose.

## What gets in

An entry must:

- Work with **physical** iPhones or iPads, not only the Simulator. Say so in the pull request, with a link to where its docs confirm it.
- Be open source, or be Apple's own documentation.
- Be maintained: not archived, and with a commit in the last 12 months on its default branch, or on the branch the entry links to.
- Be something you have used, or have checked does what its description says.

Commercial device clouds are out of scope.

## How to add one

- Put it in the section where someone would look for it, at the end of that section.
- Use the format `- [Name](link) - What it does, and why someone would pick it.` The description starts with a capital letter and ends with a period.
- Link the repository itself, not a fork, a mirror or a package registry page.
- One entry per pull request makes review quick.

## Checks

Every pull request runs these; `scripts/check.sh` runs them all locally (set `GITHUB_TOKEN` to avoid API rate limits):

- `python3 -m unittest discover -s tests`, the tests for the audit script.
- `npx awesome-lint`, the [awesome list](https://github.com/sindresorhus/awesome) style rules.
- `python3 scripts/audit.py`, which fails if any GitHub entry is missing, archived or moved, or has had no commit in 12 months, or if any other link, in the list or in a guide under `docs/`, is broken.

The audit also runs every Monday and opens an issue when an entry goes bad. Such an entry is fixed or removed.

## Gotchas

New entries for [Real-device gotchas](README.md#real-device-gotchas) are welcome too. Each one should be a problem you hit on a real device, with the fix, in a sentence or two.
