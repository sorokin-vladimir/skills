# sorokin-skills

[English version](README.md)

Скиллы для AI-агентов, которые работают в разных хостах: в первую очередь Claude Code и Codex, а дальше в любом агенте, который понимает формат [Agent Skills](https://agentskills.io).

## Плагины

| Плагин | Скиллы |
|---|---|
| `sorokin-dev` | [`commit-message`](plugins/sorokin-dev/skills/commit-message/README.ru.md): сообщения коммитов в формате Conventional Commits, где body объясняет, почему сделано изменение. Так история коммитов работает как changelog. |
| `bulkhead` | [`secrets`](https://github.com/sorokin-vladimir/bulkhead/blob/main/README.ru.md): как работать, когда bulkhead не пускает значения секретов в контекст агента, и как защитить файл. Плагин живёт в том репо; для самой защиты нужен бинарь `bulkhead`, см. [ниже](#bulkhead). |
| `secret-guard` | **Устарел**, используй `bulkhead`: он делает то же самое и забирает твои настройки, см. [ниже](#secret-guard). |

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

### bulkhead

Плагин только учит агента работать без значений. Саму защиту даёт бинарь `bulkhead`, который один раз настраивается в проекте. До версии 1.0 команды, конфиг и поведение bulkhead могут меняться без предупреждения.

1. Поставь бинарь: [bulkhead › Установка](https://github.com/sorokin-vladimir/bulkhead/blob/main/README.ru.md#установка) (Homebrew, готовые бинари или `go install`).
2. В проекте: `bulkhead install`, потом `bulkhead doctor`. Он настраивает хосты, которыми ты пользуешься: Claude Code и Codex. В Codex нужно ещё самому доверить проект и одобрить хуки. Подробности в разделе [Настройка проекта](https://github.com/sorokin-vladimir/bulkhead/blob/main/README.ru.md#настройка-проекта).
3. Поставь плагин из этого маркетплейса, как выше, только `bulkhead` вместо `sorokin-dev`: `/plugin install bulkhead@sorokin-skills` в Claude Code, `codex plugin add bulkhead@sorokin-skills` в Codex. Другие агенты берут его из своего репо: `npx skills add sorokin-vladimir/bulkhead`.

### secret-guard

Устарел: его заменяет [bulkhead](#bulkhead), а в самом secret-guard исправляются только критические ошибки. Чтобы перейти, выполни шаги выше в каждом проекте. `bulkhead install` заменяет хуки secret-guard и забирает его правила и настройки; что останется сделать тебе, описано в разделе [Переход с secret-guard](https://github.com/sorokin-vladimir/bulkhead/blob/main/README.ru.md#переход-с-secret-guard). После этого удали плагин `secret-guard`.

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
