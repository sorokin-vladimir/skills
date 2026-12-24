# sorokin-skills

[Русская версия](README.ru.md)

Agent skills that work across hosts: Claude Code and Codex first, any agent that reads the [Agent Skills](https://agentskills.io) format after that.

## Plugins

| Plugin | Skills |
|---|---|
| `sorokin-dev` | [`commit-message`](plugins/sorokin-dev/skills/commit-message/README.md): Conventional Commits messages whose body records why the change was made, so the history works as a changelog. |
| `bulkhead` | [`secrets`](https://github.com/sorokin-vladimir/bulkhead): how to work when bulkhead keeps secret values out of the agent's context, and how to protect a file. The plugin lives in that repo; the protection itself needs the `bulkhead` binary, see [below](#bulkhead). |
| `secret-guard` | **Deprecated**, use `bulkhead`: it does the same and takes over your settings, see [below](#secret-guard). |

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

### bulkhead

The plugin only teaches the agent how to work without the values. The protection itself comes from the `bulkhead` binary, set up once per project. Until bulkhead 1.0 its commands, config and behavior may change without notice.

1. Install the binary: [bulkhead › Install](https://github.com/sorokin-vladimir/bulkhead#install) (Homebrew, prebuilt binaries or `go install`).
2. In the project: `bulkhead install`, then `bulkhead doctor`. It sets up the hosts you use, Claude Code and Codex; Codex also needs you to trust the project and approve the hooks. [Set up a project](https://github.com/sorokin-vladimir/bulkhead#set-up-a-project) has the details.
3. Install the plugin from this marketplace, as above, with `bulkhead` in place of `sorokin-dev`: `/plugin install bulkhead@sorokin-skills` in Claude Code, `codex plugin add bulkhead@sorokin-skills` in Codex. Other agents get it from its own repo: `npx skills add sorokin-vladimir/bulkhead`.

### secret-guard

Deprecated: [bulkhead](#bulkhead) replaces it, and secret-guard itself gets critical fixes only. To move, follow the steps above in each project. `bulkhead install` replaces secret-guard's hooks and takes over its rules and settings; [Coming from secret-guard](https://github.com/sorokin-vladimir/bulkhead#coming-from-secret-guard) says what it leaves to you. Then remove the `secret-guard` plugin.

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
