# Участие в разработке

[English version](CONTRIBUTING.md)

## Раскладка

```
plugins/<plugin>/skills/<skill>/SKILL.md     скилл; во frontmatter только name и description
plugins/<plugin>/evals/<case>/               кейсы для `claude plugin eval`
plugins/<plugin>/.claude-plugin/plugin.json  манифест Claude Code
plugins/<plugin>/.codex-plugin/plugin.json   манифест Codex
.claude-plugin/marketplace.json              маркетплейс Claude Code
.agents/plugins/marketplace.json             маркетплейс Codex
```

## Проверки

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

Кейс состоит из `prompt.md` и `graders/*.md`. Кейсу, которому нужен shell, нужен ещё флаг `--allow-tools Bash`. Результаты пишутся в `evals/results/`, git их игнорирует. В Codex промпты прогоняются вручную и сверяются с graders.

## Релиз

Версия одна на всю коллекцию.

```sh
python3 scripts/manifests.py bump X.Y.Z
git cliff --tag vX.Y.Z -o CHANGELOG.md
git commit -am 'chore: Release vX.Y.Z'
git tag vX.Y.Z && git push && git push --tags
```

Workflow `release` проверяет, что во всех манифестах стоит версия из тега, и публикует GitHub release с заметками от git-cliff. Claude Code обновляет установленные плагины, только когда меняется версия, поэтому без bump релиз до пользователей не дойдёт.
