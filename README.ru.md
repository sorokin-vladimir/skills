# sorokin-skills

[English version](README.md)

Скиллы для AI-агентов, которые работают в разных хостах: в первую очередь Claude Code и Codex, а дальше в любом агенте, который понимает формат [Agent Skills](https://agentskills.io).

## Плагины

| Плагин | Скиллы |
|---|---|
| `sorokin-dev` | [`acceptance`](plugins/sorokin-dev/skills/acceptance/README.ru.md): критерии приёмки, каждый из которых можно пройти или провалить, до начала работы.<br>[`architecture`](plugins/sorokin-dev/skills/architecture/README.ru.md): решения об устройстве до кода, у каждого причина и отложенные варианты.<br>[`clarify`](plugins/sorokin-dev/skills/clarify/README.ru.md): интервью, которое выясняет, что нужно, зачем и чего не делаем, до планирования и разработки.<br>[`commit-message`](plugins/sorokin-dev/skills/commit-message/README.ru.md): сообщения коммитов в формате Conventional Commits, где body объясняет, почему сделано изменение. Так история коммитов работает как changelog. |
| `secret-guard` | [`secret-guard`](https://github.com/sorokin-vladimir/secret-guard/blob/main/README.ru.md): как работать, когда secret-guard не пускает значения секретов в контекст агента. Плагин живёт в том репо; для самой защиты нужен бинарь `secret-guard`, см. [ниже](#secret-guard). |

Дальше будут: сценарии для Telegram и почты, автоматизация браузера через Chrome DevTools и оркестратор разработки.

## Установка

**Claude Code**

```
/plugin marketplace add sorokin-vladimir/skills
/plugin install sorokin-dev@sorokin-skills
```

Затем включи автообновление: в `/plugin` открой вкладку **Marketplaces**, выбери `sorokin-skills` и включи его там (на странице самого плагина такого переключателя нет). Для сторонних маркетплейсов Claude Code оставляет его выключенным, и без этого новые версии не приходят.

**Codex**

```sh
codex plugin marketplace add sorokin-vladimir/skills
codex plugin add sorokin-dev@sorokin-skills
```

Codex обновляет плагины при запуске. После установки начни новую сессию.

**Другие агенты** (Cursor, Gemini CLI, OpenCode и другие)

```sh
npx skills add sorokin-vladimir/skills
```

Обновление: `npx skills update`.

### secret-guard

Плагин только учит агента работать без значений. Саму защиту даёт бинарь `secret-guard`, который один раз настраивается в проекте:

1. Поставь бинарь: [secret-guard › Установка](https://github.com/sorokin-vladimir/secret-guard/blob/main/README.ru.md#установка) (Homebrew, готовые бинари или `go install`).
2. В проекте: `secret-guard install --host claude` и/или `--host codex`, потом `secret-guard doctor`. Подробности в разделе [Настройка проекта](https://github.com/sorokin-vladimir/secret-guard/blob/main/README.ru.md#настройка-проекта).
3. Поставь плагин из этого маркетплейса, как выше, только `secret-guard` вместо `sorokin-dev`: `/plugin install secret-guard@sorokin-skills` в Claude Code, `codex plugin add secret-guard@sorokin-skills` в Codex. Другие агенты берут его из своего репо: `npx skills add sorokin-vladimir/secret-guard`.

## Настройки

Скиллы читают `~/.config/sorokin-skills/config.toml`, по секции на скилл. Проект может переопределить любое значение в `.sorokin-skills.toml` в своём корне. Скилл сам спрашивает настройки при первом использовании и записывает их. Чтобы поменять, попроси его перенастроиться.

## Changelog из коммитов

История пишется в Conventional Commits, поэтому [git-cliff](https://git-cliff.org) собирает из неё changelog:

```sh
git cliff -o CHANGELOG.md
```

Пример конфигурации — [`cliff.toml`](cliff.toml) этого репо.

## Лицензия

[MIT](LICENSE)
