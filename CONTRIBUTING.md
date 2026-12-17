# Contributing

[Русская версия](CONTRIBUTING.ru.md)

## Layout

```
plugins/<plugin>/skills/<skill>/SKILL.md     the skill; only name and description in frontmatter
plugins/<plugin>/shared/                     reference files several skills use, see below
plugins/<plugin>/evals/<case>/               eval cases for `claude plugin eval`
plugins/<plugin>/.claude-plugin/plugin.json  Claude Code manifest
plugins/<plugin>/.codex-plugin/plugin.json   Codex manifest
.claude-plugin/marketplace.json              Claude Code marketplace
.agents/plugins/marketplace.json             Codex marketplace
```

## Setup

[mise](https://mise.jdx.dev) pins every tool the repo needs: Python, git-cliff, lefthook and the linters.

```sh
mise install       # the tools at the pinned versions
mise run hooks     # the pre-commit hook
```

The pre-commit hook runs `mise run check` and scans the staged changes for secrets.

## Checks

```sh
mise run check     # everything below, as CI runs it
```

| Task | What it checks |
|---|---|
| `test` | unit tests of the scripts |
| `manifests` | skill frontmatter, versions in sync across manifests |
| `shared-check` | the copies of shared reference files match their source |
| `actions` | GitHub Actions workflows (jactionlint) |
| `secrets` | the git history for secrets (betterleaks) |
| `typos` | spelling in code and docs |
| `agents` | plugins, marketplaces and skills (agnix) |

`claude plugin validate .` and `claude plugin validate plugins/sorokin-dev` check the manifests the way Claude Code reads them; they need the `claude` CLI, so CI does not run them.

## Shared reference files

```sh
mise run shared
```

A skill installed on its own cannot read files outside its folder, so a file several skills use is copied into each of them. Edit the source in `plugins/<plugin>/shared/`, then run the task: it writes `references/<file>` into every skill whose `SKILL.md` links it. Commit the source and the copies together.

## Evals

```sh
mise run eval
```

The task runs `claude plugin eval . --runs 1 --judge-model sonnet --no-publish` in `plugins/sorokin-dev`. The default judge, Haiku, failed correct replies in the `clarify` cases. An `llm` grader judges the reply without the case's prompt, so a rubric must carry the context it needs, such as what the request ruled out. Where a word list does the job, a `regex` grader gives a steadier answer; it runs on JavaScript regular expressions, so case-insensitive matching is `flags: i`, not `(?i)`. Each case is `prompt.md` plus `graders/*.md`. A case that needs a shell also needs `--allow-tools Bash`. Results land in `evals/results/`, which git ignores. In Codex, run the prompts by hand, one at a time, and check them against the graders. Cut phrases such as "you have no shell" first: Codex reads a skill through the shell, so with them it often skips the skill.

## Release

One version for the whole collection. Needs a signing key: release commits and tags are signed.

```sh
mise run release-notes            # what goes into the next release
mise run release minor            # or major, patch, or an explicit 1.2.3
git push origin main --follow-tags
```

`feat` calls for minor, only `fix` for patch, a breaking change for major (minor while the version is 0.x). `--dry-run` runs the checks and shows the version without changing anything.

The task runs `scripts/release.py`, which:

1. Checks that you are on `main`, the working tree is clean, `main` matches `origin`, git-cliff is installed and the manifests agree on the current version.
2. Takes the version from the current one and the bump.
3. Writes the version into all four manifests and generates `CHANGELOG.md`, then shows the diff and the new changelog section.
4. Asks before committing. On no, it restores the manifests and the changelog.
5. Makes a signed commit `chore: Release vX.Y.Z` and a signed annotated tag `vX.Y.Z`.

It does not push: review the commit and the tag, then push them with the command above. The `release` workflow then checks that every manifest carries the tag's version and publishes a GitHub release with notes from git-cliff. Watch it with `gh run watch`.

### Plugins from other repos

`secret-guard` is listed in both marketplaces from its own repo through a `git-subdir` source. It is released there, with its own version and its own release flow (see its `CONTRIBUTING.md`), and its marketplace entries carry no version: `manifests.py` leaves them out of `check` and `bump`. When a change here goes with a secret-guard release, such as a new entry or a README link, release secret-guard first and push here after, so links point at a release that exists.

### By hand

The same steps without the script:

```sh
python3 scripts/manifests.py bump X.Y.Z
git cliff --tag vX.Y.Z -o CHANGELOG.md
git add CHANGELOG.md .claude-plugin .agents plugins/*/.claude-plugin plugins/*/.codex-plugin
git commit -S -m 'chore: Release vX.Y.Z'
python3 scripts/manifests.py check --tag vX.Y.Z && \
git tag -s vX.Y.Z -m 'Release vX.Y.Z' && \
git push && \
git push origin vX.Y.Z
```

- `bump` writes the version into all four manifests: both marketplaces and both plugin manifests. Claude Code only updates installed plugins when the version changes, so every release needs it.
- `git cliff --tag` files the commits since the last tag under the new version before the tag exists. `chore` commits stay out of the changelog. Read `CHANGELOG.md` before committing.
- The tag is annotated and signed (`-s`): it records who released what and when, and `git describe` sees it.
- Push the tag by name, so no other local tag leaves with it.
