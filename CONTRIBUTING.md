# Contributing

[Русская версия](CONTRIBUTING.ru.md)

## Layout

```
plugins/<plugin>/skills/<skill>/SKILL.md     the skill; only name and description in frontmatter
plugins/<plugin>/evals/<case>/               eval cases for `claude plugin eval`
plugins/<plugin>/.claude-plugin/plugin.json  Claude Code manifest
plugins/<plugin>/.codex-plugin/plugin.json   Codex manifest
.claude-plugin/marketplace.json              Claude Code marketplace
.agents/plugins/marketplace.json             Codex marketplace
```

## Checks

```sh
python3 -m unittest discover -s tests
python3 scripts/manifests.py check
claude plugin validate .
claude plugin validate plugins/sorokin-dev
```

## Evals

```sh
cd plugins/sorokin-dev
claude plugin eval . --runs 1 --no-publish
```

Each case is `prompt.md` plus `graders/*.md`. A case that needs a shell also needs `--allow-tools Bash`. Results land in `evals/results/`, which git ignores. In Codex, run the prompts by hand and check them against the graders.

## Release

One version for the whole collection. Needs [git-cliff](https://git-cliff.org) (`brew install git-cliff`) and a signing key: release commits and tags are signed.

```sh
python3 scripts/release.py --dry-run    # checks and the version it would release
python3 scripts/release.py              # release
python3 scripts/release.py 1.0.0        # release an explicit version
```

The script:

1. Checks that you are on `main`, the working tree is clean, `main` matches `origin`, git-cliff is installed and the manifests agree on the current version.
2. Picks the version by semver from the Conventional Commits since the last tag (`git cliff --bumped-version`): a breaking change bumps major, `feat` bumps minor, only `fix` bumps patch; while the version is 0.x, a breaking change bumps minor. With no `feat` or `fix` since the last tag it stops: pass a version to release anyway.
3. Writes the version into all four manifests and generates `CHANGELOG.md`, then shows the diff and the new changelog section.
4. Asks before committing. On no, it restores the manifests and the changelog.
5. Makes a signed commit `chore: Release vX.Y.Z` and a signed annotated tag `vX.Y.Z`.
6. Asks before pushing `main` and the tag (`--push` skips the question). On no, both stay local.

The `release` workflow then checks that every manifest carries the tag's version and publishes a GitHub release with notes from git-cliff. Watch it with `gh run list --workflow release --limit 1`.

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
