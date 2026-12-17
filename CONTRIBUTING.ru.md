# Участие в разработке

[English version](CONTRIBUTING.md)

## Раскладка

```
plugins/<plugin>/skills/<skill>/SKILL.md     скилл; во frontmatter только name и description
plugins/<plugin>/shared/                     справочные файлы для нескольких скиллов, см. ниже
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
| `shared-check` | копии общих справочных файлов совпадают с исходником |
| `actions` | GitHub Actions workflows (jactionlint) |
| `secrets` | историю git на секреты (betterleaks) |
| `typos` | опечатки в коде и документации |
| `agents` | плагины, маркетплейсы и скиллы (agnix) |

`claude plugin validate .` и `claude plugin validate plugins/sorokin-dev` проверяют манифесты так, как их читает Claude Code. Им нужен CLI `claude`, поэтому в CI они не запускаются.

## Общие справочные файлы

```sh
mise run shared
```

Скилл, установленный отдельно, не видит файлов за пределами своей папки, поэтому файл, который нужен нескольким скиллам, копируется в каждый из них. Правь исходник в `plugins/<plugin>/shared/`, потом запусти задачу: она запишет `references/<файл>` в каждый скилл, чей `SKILL.md` на него ссылается. Исходник и копии коммить вместе.

## Evals

```sh
mise run eval
```

Задача запускает `claude plugin eval . --runs 1 --judge-model sonnet --no-publish` в `plugins/sorokin-dev`. Судья по умолчанию, Haiku, в кейсах `clarify` проваливал правильные ответы. Grader типа `llm` судит ответ без промпта кейса, поэтому весь нужный контекст, например что запрос исключил, должен быть в самой рубрике. Где хватает списка слов, `regex` даёт более стабильный ответ. Он работает на регулярных выражениях JavaScript, поэтому поиск без учёта регистра задаётся через `flags: i`, а не `(?i)`. Кейс состоит из `prompt.md` и `graders/*.md`. Кейсу, которому нужен shell, нужен ещё флаг `--allow-tools Bash`. Результаты пишутся в `evals/results/`, git их игнорирует. В Codex промпты прогоняются вручную, по одному, и сверяются с graders. Фразы вроде «you have no shell» сначала убери: Codex читает навык через shell и с ними часто его пропускает.

## Релиз

Версия одна на всю коллекцию. Нужен ключ для подписи: релизные коммиты и теги подписываются.

```sh
mise run release-notes            # что войдёт в следующий релиз
mise run release minor            # или major, patch, или явная 1.2.3
git push origin main --follow-tags
```

`feat` требует minor, только `fix` — patch, breaking change — major (minor, пока версия 0.x). `--dry-run` прогоняет проверки и показывает версию, ничего не меняя.

Задача запускает `scripts/release.py`, который:

1. Проверяет, что ты на `main`, рабочее дерево чистое, `main` совпадает с `origin`, git-cliff установлен, а манифесты согласны в текущей версии.
2. Считает версию от текущей и типа повышения.
3. Записывает версию во все четыре манифеста и генерирует `CHANGELOG.md`, затем показывает diff и новую секцию changelog.
4. Спрашивает перед коммитом. При отказе возвращает манифесты и changelog как было.
5. Делает подписанный коммит `chore: Release vX.Y.Z` и подписанный annotated-тег `vX.Y.Z`.

Сам не пушит: посмотри коммит и тег, потом отправь их командой выше. Дальше workflow `release` проверяет, что во всех манифестах стоит версия из тега, и публикует GitHub release с заметками от git-cliff. Следить за ним: `gh run watch`.

### Плагины из других репо

`secret-guard` подключён в оба маркетплейса из своего репо через источник `git-subdir`. Он выпускается там, со своей версией и своим процессом релиза (см. его `CONTRIBUTING.md`), а его записи в маркетплейсах версии не несут: `manifests.py` не трогает их в `check` и `bump`. Если изменение здесь идёт вместе с релизом secret-guard, например новая запись или ссылка в README, сначала релиз secret-guard, потом push здесь, чтобы ссылки вели на существующий релиз.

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
