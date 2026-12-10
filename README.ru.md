# sorokin-skills

[English version](README.md)

Скиллы для AI-агентов, которые работают в разных хостах: в первую очередь Claude Code и Codex, а дальше в любом агенте, который понимает формат [Agent Skills](https://agentskills.io).

## Плагины

| Плагин | Скиллы |
|---|---|
| `sorokin-dev` | [`commit-message`](plugins/sorokin-dev/skills/commit-message/README.ru.md): сообщения коммитов в формате Conventional Commits, где body объясняет, почему сделано изменение. Так история коммитов работает как changelog. |
| `secret-guard` | `secret-guard`: как работать, когда [secret-guard](https://github.com/sorokin-vladimir/secret-guard) не пускает значения секретов в контекст агента. Плагин живёт в том репо; для самой защиты нужны бинарь `secret-guard` и его команда `install`. |

Дальше будут: сценарии для Telegram и почты, автоматизация браузера через Chrome DevTools и оркестратор разработки.

## Установка

**Claude Code**

```
/plugin marketplace add sorokin-vladimir/skills
/plugin install sorokin-dev@sorokin-skills
```

Затем включи автообновление для маркетплейса `sorokin-skills` в `/plugin`. Для сторонних маркетплейсов Claude Code оставляет его выключенным, и без этого новые версии не приходят.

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
