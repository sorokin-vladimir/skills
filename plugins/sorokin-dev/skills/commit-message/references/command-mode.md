# Command mode

The deliverable is one command the person pastes into their terminal.

## Shape

- Name each file in `git add`, as explicit paths. The command stages exactly the files of the commit.
- Pass the title as the first `-m` and each body paragraph and the footer block as a further `-m`; git joins them with blank lines. Line breaks inside a quoted paragraph stay as they are.
- Join the steps with `&&`, so the commit runs only when staging succeeded.

## Layout

The person reads the command before running it, so lay it out one item per line:

- `git add` with two or more files: each file on its own line, the first one included.
- `git commit` with two or more `-m`: each `-m` on its own line, the title's included.
- Every line but the last ends with ` \` (`` ` `` in PowerShell); the lines after a `git add` or `git commit` are indented by two spaces.

A single file or a single `-m` stays on the command's own line.

## Quoting

Write for a POSIX shell (bash, zsh) unless the environment is PowerShell.

- **POSIX:** single quotes. A `'` inside the text becomes `'\''`.
- **PowerShell:** single quotes. A `'` inside the text becomes `''`. PowerShell 7 understands `&&`; for Windows PowerShell 5.1 put each command on its own line. Line continuation is a backtick, not `\`.

## Several commits

When the person accepted a split, chain all commits into one command, each step ending with `&& \`:

```sh
git reset -q && \
git add \
  src/retry.ts \
  src/retry.test.ts && \
git commit \
  -m 'fix(webhooks): #482 Retry deliveries on 503' \
  -m 'Deliveries were dropped ...' \
  -m 'Closes #482' && \
git add README.md && \
git commit -m 'docs: Fix webhook setup link'
```

`git reset -q` comes first only when something is staged: it clears the index so each `git add` builds its commit from scratch. It leaves the working tree untouched.

**Partially staged files.** When a file has both staged and unstaged changes (staged with `git add -p`), `git reset` would throw away that hunk selection. Give the messages in text mode instead, one per commit, and tell the person why.

## Single commit, already staged

When the index already holds exactly the commit, skip `git add`:

```sh
git commit \
  -m 'feat(auth): #91 Lock account after 5 failed logins' \
  -m 'Brute-force attempts ...' \
  -m 'Closes #91'
```
