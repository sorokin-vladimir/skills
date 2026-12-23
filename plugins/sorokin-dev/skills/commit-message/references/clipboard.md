# Clipboard

Runs when `clipboard` is `true`, once the message has passed the delivery checks.

## What to copy

- **Command mode:** the whole command, exactly as shown in the reply.
- **Text mode:** the title only. With several commits, the first commit's title.

The reply always shows the full message or command too: the person reads it before running it, and copying may fail.

## How to copy

Feed the text through a heredoc with a quoted delimiter, so the shell leaves quotes, `$`, backticks and backslashes alone. `awk` drops the final newline, so that a pasted command waits for the person to press Enter:

```sh
awk 'NR>1{printf "\n"}{printf "%s",$0}' <<'COMMIT_TEXT' | LC_ALL=en_US.UTF-8 pbcopy
fix(webhooks): #482 Retry deliveries on 503
COMMIT_TEXT
```

| System | Copy with |
|---|---|
| macOS | `LC_ALL=en_US.UTF-8 pbcopy` |
| Linux, Wayland | `wl-copy >/dev/null 2>&1` |
| Linux, X11 | `xclip -selection clipboard >/dev/null 2>&1` |
| Windows, PowerShell | `Set-Clipboard -Value @'...'@`, with the text on its own lines between `@'` and `'@` |

This only puts text on the clipboard. The `git add` and `git commit` inside it are never run.

## What to say

- Copied: one line under the message saying what is on the clipboard, the command or the title.
- Not copied, because there is no shell or no such tool, or the copy command failed: one line saying so. Install nothing.
- When `SSH_CONNECTION` is set or the session runs in the cloud, skip copying and say so: the clipboard there is not the person's.

When the message changes after the person's remarks, copy the new version.
