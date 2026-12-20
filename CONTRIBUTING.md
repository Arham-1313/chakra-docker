# Contributing

This repo holds the Docker stack for Chakra, the CMS behind iitr.ac.in: the compose file, Dockerfiles and nginx configuration that run the editor, backend, transpiler and their services together, and the setup guide for running it all on your laptop.
If the setup guide doesn't work for you, that's a bug worth reporting.
Chakra is built and maintained by IMG, IIT Roorkee, and this repo is taking part in MergeFest 2026, IMG's contribution event. If you're here for MergeFest, start with [Taking part in MergeFest](#taking-part-in-mergefest).

Chakra is five repos: the [editor](https://github.com/IMGIITRoorkee/chakra-frontend) (Next.js), the [backend](https://github.com/IMGIITRoorkee/chakra-backend) (Django), the [transpiler](https://github.com/IMGIITRoorkee/chakra-core) (Scala) that builds pages from XML, the [component library](https://github.com/IMGIITRoorkee/chakra-library) (CSS and JavaScript every page loads), and the [Docker stack](https://github.com/IMGIITRoorkee/chakra-docker) that runs them together (this repo).

## Taking part in MergeFest

1. **Register** on <https://mergefest.channeli.in> with your GitHub username and your year. The bot only lets registered people claim issues, and it picks up new registrations within a few minutes.
2. **Pick an issue** labelled [easy](https://github.com/IMGIITRoorkee/chakra-docker/labels/easy), [medium](https://github.com/IMGIITRoorkee/chakra-docker/labels/medium) or [hard](https://github.com/IMGIITRoorkee/chakra-docker/labels/hard) that has no assignee. An issue can be claimed only if it has exactly one of these labels.
3. **Comment `/claim`** on it. The bot assigns it to you if the rules below allow it, or replies with the reason it can't. Comment `/unclaim` to give it back.
4. **Open a pull request** that closes it before the claim runs out. A draft pull request counts, so open one early.

| | Easy | Medium | Hard |
| --- | --- | --- | --- |
| Who can claim | 1st years | 1st and 2nd years | 1st and 2nd years |
| Points on merge | 15 | 30 | 60 |
| Most per person in this repo | 3 | 5 | no limit |
| Claim released if no pull request within | 1 day | 2 days | 4 days |

- You can hold at most 2 open issues in this repo and 4 across all MergeFest repos at once. A slot frees up when your pull request is merged, when you `/unclaim`, or when the claim runs out.
- Issues labelled [newcomer](https://github.com/IMGIITRoorkee/chakra-docker/labels/newcomer) are kept for first-timers: you can claim one only if you have no merged pull request in MergeFest yet and hold no other issue.
- Found a real problem? Open an issue. Once a maintainer labels it, you can claim it even at your limit, and it doesn't count toward the limits. The year rule still applies.
- Points go to the author of the merged pull request for each issue it closes that is assigned to them.

If an issue asks for a proposal, post your plan as a comment first and wait for a maintainer to agree.
The full rules are at <https://mergefest.channeli.in>.

## Setup

Follow the [setup guide in the README](https://github.com/IMGIITRoorkee/chakra-docker#readme). It clones the other four repos into `codebase/` and starts the whole stack with Docker Compose. [chakra-troubleshooting.md](chakra-troubleshooting.md) covers the common problems.

Fork [IMGIITRoorkee/chakra-docker](https://github.com/IMGIITRoorkee/chakra-docker) on GitHub, then clone your fork and add the original as `upstream`:

```sh
git clone https://github.com/<your-username>/chakra-docker.git
cd chakra-docker
git remote add upstream https://github.com/IMGIITRoorkee/chakra-docker.git
```

## Checks

CI runs these on every pull request ([`infra-quality.yml`](.github/workflows/infra-quality.yml)). Run the ones that match what you changed:

```sh
bash -n path/to/script.sh                                   # shell syntax
git ls-files -z '*.sh' | xargs -0 shellcheck --severity=error --shell=bash
cp postgres/database_stencil.env postgres/database.env       # once, if you haven't
cp rabbitmq/message_broker_stencil.env rabbitmq/message_broker.env
docker compose config --quiet                                # compose file is valid
git ls-files '*.sh' '*.py' '*.yml' '*.yaml' | xargs python3 .github/scripts/comment_lint.py
```

CI also checks that every service pins a non-root user, and runs `nginx -t` and a few requests against the nginx configuration. If you change anything under `nginx/`, read the `nginx` job in the workflow.

## Pull requests

- Fork the repo, and start each issue on a new branch from an up-to-date `master`:

  ```sh
  git fetch upstream
  git switch -c <short-branch-name> upstream/master
  ```

- Open the pull request from that branch in your fork against `master`. One issue per pull request.
- The description must close the issue (`Closes #12`), and you must be assigned to it. The `Linked issue` check fails without it.
- Fill in the `## Summary` and `## Test plan` sections of the [pull request template](.github/PULL_REQUEST_TEMPLATE.md).
- The title says what the pull request does, e.g. "Show the page title in the preview tab". Leave out issue numbers and prefixes like `feat:`.
- Commit messages are one line in the imperative, saying what the commit does. Maintainers merge with a merge commit, so every commit in your branch ends up in `master`: squash "fix typo" commits into the one they fix before asking for review.
- If it isn't finished yet, open it as a draft.
- Add or update tests when you change behaviour.
- Fill in every section of the pull request template, including the **Merge Danger** (can a revert undo it, and what could break) and the AI tools you used.

## Review

Every pull request needs two things before it can be merged:

- **CI passes.** Every check on the pull request must be green.
- **One approving review** from a maintainer. Maintainers are the IMG CMS team in [`.github/CODEOWNERS`](.github/CODEOWNERS), and they are asked to review automatically when you open the pull request.

Reviewers may ask for changes. Push new commits to the same branch instead of opening a new pull request, reply to every comment, and resolve a conversation only once you've dealt with it. A new push dismisses earlier approvals, so ask for a re-review when you're done.

## Ground rules

- Test a setup change from a clean clone, and say in the pull request which OS and Docker version you used.
- Never commit a filled-in `.env` file, a password, a token or a certificate. Only the `*_stencil.env` templates belong in the repo.
- Keep the stack runnable on Linux, macOS and Windows (WSL 2).
- Don't add or change anything about how Chakra is deployed to servers; maintainers handle that.

## Reporting bugs and security issues

Open an issue with the bug report template: what you did, what you expected, what happened, and the commit you tested.

Don't open a public issue or pull request for a security problem, such as a way to see or change data you shouldn't. Report it privately as described in [SECURITY.md](SECURITY.md).

## Code of conduct

Be kind, especially to people opening their first pull request. See [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md).

## AI tools

You can use AI tools, but say which ones in the pull request, and be ready to explain every line of your code.
