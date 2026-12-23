# commit-message

[Русская версия](README.ru.md)

Writes commit messages so that the git history can serve as the project's changelog: a short Conventional Commits title, and a short body that says why the change was made and why non-obvious decisions were made that way.

The skill only writes. You stage and commit, or paste the command it gives you.

## What it does

- Reads the staged diff, the branch name and the last commits, and follows the repo's language, scopes and wrap width.
- Puts the task id into the title so GitHub links the commit: `fix(webhooks): #482 Retry deliveries on 503`. Keys from other trackers go in the same place: `ABC-123`.
- Takes the id from the conversation or the branch name (`fix/482-retry`), never guesses one.
- Takes the reason for the change from the conversation, the issue, or comments in the code. When there is none, it asks you instead of inventing one.
- Notices unrelated changes in one diff and offers to split them into several commits.

## Settings

Asked on first use and saved in `~/.config/sorokin-skills/config.toml`, section `[commit_message]`. A project can override them in `.sorokin-skills.toml`.

| Key | Meaning | Default |
|---|---|---|
| `output` | `text`: title and body to paste; `command`: a ready `git add ... && git commit ...` | `text` |
| `clipboard` | also copy the result to the clipboard: the whole command, or only the title in `text` mode | `false` |
| `closes_footer` | add `Closes #123` when a task id is known | `true` |
| `body_wrap` | wrap the body at 72 characters, or `0` for no wrapping | `72` |
| `co_authored_by` | a `Co-Authored-By:` line to append, or `""` | `""` |

You can also switch per request: "give me the command".

## Example

```
fix(webhooks): #482 Retry deliveries on 503

Deliveries were dropped for good when the receiver answered 503 once,
which happens during their deploys. The sender now retries three times
with exponential backoff before marking a delivery failed

Retries stay in the worker rather than the queue: the queue's own retry
would reorder deliveries for the same endpoint

Closes #482
```
