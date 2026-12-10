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

## Подготовка

[mise](https://mise.jdx.dev) закрепляет версии всех инструментов, которые нужны репо: Python, git-cliff, lefthook и линтеры.

```sh
mise install       # инструменты в закреплённых версиях
mise run hooks     # pre-commit хук
```

Pre-commit хук запускает `mise run check` и проверяет изменения в индексе на секреты.

## Проверки

```sh
mise run check     # всё из таблицы ниже, так же, как в CI
```

| Задача | Что проверяет |
|---|---|
| `test` | unit-тесты скриптов |
| `manifests` | frontmatter скиллов и совпадение версий во всех манифестах |
| `actions` | GitHub Actions workflows (jactionlint) |
| `secrets` | историю git на секреты (betterleaks) |
| `typos` | опечатки в коде и документации |
| `agents` | плагины, маркетплейсы и скиллы (agnix) |

`claude plugin validate .` и `claude plugin validate plugins/sorokin-dev` проверяют манифесты так, как их читает Claude Code. Им нужен CLI `claude`, поэтому в CI они не запускаются.

## Evals

```sh
mise run eval
```

Задача запускает `claude plugin eval . --runs 1 --no-publish` в `plugins/sorokin-dev`. Кейс состоит из `prompt.md` и `graders/*.md`. Кейсу, которому нужен shell, нужен ещё флаг `--allow-tools Bash`. Результаты пишутся в `evals/results/`, git их игнорирует. В Codex промпты прогоняются вручную и сверяются с graders.

## Релиз

Версия одна на всю коллекцию. Нужен ключ для подписи: релизные коммиты и теги подписываются.

```sh
mise run release --dry-run    # проверки и версия, которая выйдет
mise run release              # релиз
mise run release 1.0.0        # релиз с явной версией
```

Задача запускает `scripts/release.py` с теми же аргументами.

Скрипт:

1. Проверяет, что ты на `main`, рабочее дерево чистое, `main` совпадает с `origin`, git-cliff установлен, а манифесты согласны в текущей версии.
2. Выбирает версию по semver из Conventional Commits с последнего тега (`git cliff --bumped-version`): breaking change поднимает мажорную, `feat` — минорную, только `fix` — патч; пока версия 0.x, breaking change поднимает минорную. Если с последнего тега нет ни `feat`, ни `fix`, останавливается. Чтобы выпустить всё равно, передай версию явно.
3. Записывает версию во все четыре манифеста и генерирует `CHANGELOG.md`, затем показывает diff и новую секцию changelog.
4. Спрашивает перед коммитом. При отказе возвращает манифесты и changelog как было.
5. Делает подписанный коммит `chore: Release vX.Y.Z` и подписанный annotated-тег `vX.Y.Z`.
6. Спрашивает перед push `main` и тега (`--push` пропускает вопрос). При отказе коммит и тег остаются локально.

Дальше workflow `release` проверяет, что во всех манифестах стоит версия из тега, и публикует GitHub release с заметками от git-cliff. Следить за ним: `gh run list --workflow release --limit 1`.

### Вручную

Те же шаги без скрипта:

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

- `bump` записывает версию во все четыре манифеста: оба маркетплейса и оба манифеста плагина. Claude Code обновляет установленные плагины, только когда меняется версия, поэтому без bump релиз до пользователей не дойдёт.
- `git cliff --tag` относит коммиты с последнего тега к новой версии ещё до того, как тег создан. Коммиты `chore` в changelog не попадают. Перед коммитом посмотри `CHANGELOG.md`.
- Тег annotated и подписанный (`-s`): в нём записано, кто и когда выпустил версию, и его видит `git describe`.
- Тег пушится по имени, чтобы вместе с ним не ушли другие локальные теги.
