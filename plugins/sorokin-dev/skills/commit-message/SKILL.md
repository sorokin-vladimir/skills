---
name: commit-message
description: Commit message writing in Conventional Commits format, with a body that records why the change was made. Use when the person asks for a commit message, asks to commit changes, or wants changes split into several commits.
---

# Commit message

You write the message; the person makes the commit. Your output is text, or a command the person runs. The project's history is its changelog: a reader months from now must learn what changed from the title and why from the body.

## 1. Settings

Read the `[commit_message]` section of `~/.config/sorokin-skills/config.toml`, then of `.sorokin-skills.toml` at the repo root. Project values win over global ones; settings stated in the current request win over both.

| Key | Values | Default |
|---|---|---|
| `output` | `"text"` or `"command"` | `"text"` |
| `clipboard` | `true` or `false` | `false` |
| `closes_footer` | `true` or `false` | `true` |
| `body_wrap` | `72`, or `0` for no wrapping | `72` |
| `co_authored_by` | the exact trailer line, `""` for none | `""` |

When a key has no value in either file and the request does not state it, run first-run setup from [references/setup.md](references/setup.md).

Done when every key has a value.

## 2. Gather

Run in one call:

```sh
git status --short && git branch --show-current && git diff --staged && git log -20 --format='%s%n%b%n---'
```

- When nothing is staged, read `git diff` and the untracked files instead, and work out which files belong in the commit. Staging stays with the person: in text mode, list the files to add; in command mode, name them in `git add`.
- From the log, learn the repo's conventions: message language, scopes in use, how task ids appear, the wrap width actually used. Titles are always Conventional Commits; the details follow the history.

Done when you know the change set, the branch name, the message language and the scopes in use.

## 3. Find the why

The diff shows what changed; the message must also carry why. Every reason you write traces to evidence, taken in this order:

1. The current conversation.
2. The linked issue: when a task id is known and `gh` is available, `gh issue view <number> --json title,body`.
3. Comments and docs in the changed files.
4. The diff, which only ever tells you what.

When the evidence gives no reason, ask the person one question about it and wait. A guessed reason turns history into fiction, which is worse than a missing one.

**Task id.** Take it from the request or conversation first, then from the branch name (`feat/123-retry`, `123-retry`, `ABC-123-retry`). Use only an id found there. With none found, write the title without one and move on.

Done when every reason in your draft traces to a source.

## 4. Group

One logical change per commit. When the change set mixes unrelated changes (a bug fix plus an unrelated rename), say so and propose a split: each commit with its files and message. The person may decline; then write one message for everything.

## 5. Write

```
type(scope)!: #123 subject

Why the change was made, in one to three sentences

Why a non-obvious decision was made this way, when there is one

Impact:
- Config: NEW_VAR, default 3

BREAKING CHANGE: what breaks and how to migrate
Closes #123
Co-Authored-By: ...
```

**Title**

- The whole line is 50 characters at most, counted. Go up to 70 only when 50 cannot hold the meaning.
- `type` is one of: `feat`, `fix`, `refactor`, `perf`, `docs`, `test`, `build`, `ci`, `chore`, `style`, `revert`.
- `scope` is one scope the history already uses, else the module or directory the change lives in. Write `type: subject` when no single scope fits, and when the history writes its titles without scopes.
- The task id sits right after the colon: `#123` for GitHub issues, the tracker's key (`ABC-123`) for others. GitHub links `#123` to the issue on its own.
- The subject is imperative, starts with a capital letter and has no trailing period. The capital goes on the first word after the colon, or after the task id when there is one: `fix(webhooks): #482 Retry deliveries on 503`. This holds even when the history writes lowercase.
- A breaking change gets `!` before the colon and a `BREAKING CHANGE:` footer.

**Body**

- Make the body as short as it can be without losing meaning. Most commits need one short paragraph. This holds even when the history writes long bodies.
- The first paragraph says why the change was made, in one to three sentences. It is the core of the message. The diff shows what changed, so name the what only as far as the why needs it to make sense.
- When the change holds a non-obvious decision, say why it was made this way, in a sentence or two.
- Mention a rejected alternative only when the current choice is hard to understand without it.
- Leave out what the diff already shows: how the code works, lists of cases, names of files and functions, tests added. Say each fact once: a migration, config key, dependency or deprecation goes in the Impact block only, and a behavior change the title or the first paragraph states needs no Impact item.
- Once the draft is done, cut it: drop every sentence whose loss would not change what the reader understands or does.
- Use a bullet list when the commit holds several changes.
- Each paragraph and each bullet item ends on its last word, with no closing punctuation. Sentences inside a paragraph keep their periods; only the final mark goes. The `Impact:` label keeps its colon, and a closing bracket, quote or backtick that pairs an earlier one stays.
- Wrap lines at `body_wrap` characters; with `0`, one line per paragraph.
- Write in the language of the history; English in a new repo.
- Keep secrets, tokens and personal data out of the message.
- Leave the body out only when the title alone says both what and why, as for a typo fix.

**Impact block**

Consequences a reader of the code would miss but whoever deploys or upgrades needs. Add the block when at least one category applies, listing only the categories that do:

| Category | What goes in | Where the evidence is |
|---|---|---|
| Migrations | schema or data migrations, manual steps after deploy (reindex, cache flush) | migration files in the diff, the conversation |
| Config | env variables and config keys added, renamed or removed; changed defaults | `.env.example`, config files, env reads in code |
| Dependencies | dependencies added or removed, major upgrades | `package.json`, `go.mod`, `pyproject.toml`, lock files |
| Deprecations | what is deprecated and what replaces it | the diff, the conversation |
| Behavior | noticeable changes that keep compatibility: a new default, background jobs, limits, load | the diff, the conversation |

- Every item traces to evidence, as in step 3. An item you can only infer is a question for the person, never a line in the block: when the diff shows a migration but not whether a manual step is needed, ask.
- A breaking change goes to the `BREAKING CHANGE:` footer, where changelog and semver tools read it; the block holds what keeps compatibility.
- The label and category names are in the message language.

**Footers**, in this order, each only when it applies:

1. `BREAKING CHANGE: ...` for a breaking change.
2. `Closes #123` (or `Closes ABC-123`) when a task id was found and `closes_footer` is `true`.
3. The `co_authored_by` line, when it is set.

## 6. Deliver

- **Text mode:** the title in one code block, the body with footers in another, so each copies cleanly. Below them, the files to stage when they are not staged yet.
- **Command mode:** follow [references/command-mode.md](references/command-mode.md).
- **Clipboard:** when `clipboard` is `true`, also copy the command, or in text mode the title alone, following [references/clipboard.md](references/clipboard.md). When it is `false`, leave the clipboard untouched.

When the person asked you to commit or push, deliver the message or command all the same, and say that running it is theirs.

Before you deliver, check each point:

- The title is Conventional Commits and fits 50 characters, or 70 with a reason.
- Every reason traces to evidence from step 3.
- The task id, if any, came from the request, the conversation or the branch name.
- The body leads with the why, and no sentence of it can go without losing meaning.
- Every non-obvious decision in the diff has its reason in the body.
- No paragraph or bullet item ends with punctuation.
- Every migration, config change, dependency change and deprecation in the diff appears in the Impact block, and so does every behavior change the title or the first paragraph does not already state.
- The footers match the settings.
- No `git add` or `git commit` has been run by you.
