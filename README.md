# sorokin-skills

[Русская версия](README.ru.md)

Agent skills that work across hosts: Claude Code and Codex first, any agent that reads the [Agent Skills](https://agentskills.io) format after that.

## Plugins

| Plugin | Skills |
|---|---|
| `sorokin-dev` | [`acceptance`](plugins/sorokin-dev/skills/acceptance/README.md): acceptance criteria that each pass or fail, agreed before the work starts.<br>[`architecture`](plugins/sorokin-dev/skills/architecture/README.md): design decisions agreed before code, each with its reason and the options set aside.<br>[`clarify`](plugins/sorokin-dev/skills/clarify/README.md): an interview that settles what is needed, why, and what is out of scope, before planning or building.<br>[`commit-message`](plugins/sorokin-dev/skills/commit-message/README.md): Conventional Commits messages whose body records why the change was made, so the history works as a changelog. |
| `secret-guard` | [`secret-guard`](https://github.com/sorokin-vladimir/secret-guard): how to work when secret-guard keeps secret values out of the agent's context. The plugin lives in that repo; the protection itself needs the `secret-guard` binary, see [below](#secret-guard). |

More are on the way: Telegram and email workflows, browser automation through Chrome DevTools, and a development orchestrator.

## Install

**Claude Code**

```
/plugin marketplace add sorokin-vladimir/skills
/plugin install sorokin-dev@sorokin-skills
```

Then turn on auto-update: in `/plugin`, open the **Marketplaces** tab, select `sorokin-skills` and turn it on there (the plugin's own page has no such switch). Claude Code leaves it off for third-party marketplaces, and without it new versions do not arrive.

**Codex**

```sh
codex plugin marketplace add sorokin-vladimir/skills
codex plugin add sorokin-dev@sorokin-skills
```

Codex updates plugins when it starts. Start a new session after installing.

**Other agents** (Cursor, Gemini CLI, OpenCode and others)

```sh
npx skills add sorokin-vladimir/skills
```

Update with `npx skills update`.

### secret-guard

The plugin only teaches the agent how to work without the values. The protection itself comes from the `secret-guard` binary, set up once per project:

1. Install the binary: [secret-guard › Install](https://github.com/sorokin-vladimir/secret-guard#install) (Homebrew, prebuilt binaries or `go install`).
2. In the project: `secret-guard install --host claude` and/or `--host codex`, then `secret-guard doctor`. [Set up a project](https://github.com/sorokin-vladimir/secret-guard#set-up-a-project) has the details.
3. Install the plugin from this marketplace, as above, with `secret-guard` in place of `sorokin-dev`: `/plugin install secret-guard@sorokin-skills` in Claude Code, `codex plugin add secret-guard@sorokin-skills` in Codex. Other agents get it from its own repo: `npx skills add sorokin-vladimir/secret-guard`.

## Settings

Skills read `~/.config/sorokin-skills/config.toml`, one section per skill. A project can override any value in `.sorokin-skills.toml` at its root. A skill asks for its settings on first use and writes them for you; ask it to reconfigure to change them.

## Changelog from commits

The history is written in Conventional Commits, so [git-cliff](https://git-cliff.org) turns it into a changelog:

```sh
git cliff -o CHANGELOG.md
```

This repo ships its own [`cliff.toml`](cliff.toml) as an example.

## License

[MIT](LICENSE)
