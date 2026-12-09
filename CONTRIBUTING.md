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

One version for the whole collection.

```sh
python3 scripts/manifests.py bump X.Y.Z
git cliff --tag vX.Y.Z -o CHANGELOG.md
git commit -am 'chore: Release vX.Y.Z'
git tag vX.Y.Z && git push && git push --tags
```

The `release` workflow checks that every manifest carries the tag's version and publishes a GitHub release with notes from git-cliff. Claude Code only updates installed plugins when the version changes, so every release needs the bump.
