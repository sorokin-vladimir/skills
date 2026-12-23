# First-run setup

Runs when a `[commit_message]` key has no value in either config file and the request does not state it.

## Ask

Ask about the missing keys only, all in one message, each with its default so the person can answer "defaults":

1. **Output** (`output`): the message as text that you paste yourself (`text`, default), or a ready `git add ... && git commit ...` command (`command`).
2. **Clipboard** (`clipboard`): also copy the result to the clipboard, replacing what is there: the whole command in `command` mode, the title alone in `text` mode. Default: no.
3. **Closes footer** (`closes_footer`): add `Closes #123` when a task id is known, so the issue closes when the commit reaches the default branch. Default: yes.
4. **Body wrap** (`body_wrap`): wrap the body at 72 characters (default, reads well in `git log` and passes commitlint), or no wrapping (`0`, reads well on GitHub and in IDEs).
5. **Co-author trailer** (`co_authored_by`): a `Co-Authored-By:` line to append, written out exactly, or none (default; many agent hosts add their own).

Mention that a project can override any of these in `.sorokin-skills.toml` at its root.

## Save

Write the answers to the `[commit_message]` section of `~/.config/sorokin-skills/config.toml`. Create the file and its folder when they do not exist. Leave every other section and key as it is.

```toml
[commit_message]
output = "text"
clipboard = false
closes_footer = true
body_wrap = 72
co_authored_by = ""
```

Done when the file holds a value for every key. Then go on with the commit message.

## Reconfigure

When the person asks to reconfigure commit-message, ask all five questions with their current values as defaults, and save the same way.
