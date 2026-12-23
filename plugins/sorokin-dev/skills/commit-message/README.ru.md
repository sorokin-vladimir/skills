# commit-message

[English version](README.md)

Пишет сообщения коммитов так, чтобы история git могла заменить changelog проекта. Title — короткий, в формате Conventional Commits. Body коротко объясняет, почему сделано изменение и почему неочевидные решения именно такие.

Скилл только пишет. Добавляешь файлы в индекс и коммитишь ты сам: вручную или вставив готовую команду от скилла.

## Что делает

- Читает staged diff, имя ветки и последние коммиты и подстраивается под принятые в репо язык, scope и ширину переноса.
- Ставит номер задачи в title, чтобы GitHub связал коммит с issue: `fix(webhooks): #482 Retry deliveries on 503`. Ключи других трекеров встают на то же место: `ABC-123`.
- Номер берёт из разговора или из имени ветки (`fix/482-retry`) и никогда не угадывает.
- Причину изменения берёт из разговора, issue или комментариев в коде. Если причины нигде нет, спрашивает тебя, а не придумывает.
- Замечает несвязанные изменения в одном diff и предлагает разбить их на несколько коммитов.

## Настройки

Скилл спрашивает их при первом использовании и сохраняет в `~/.config/sorokin-skills/config.toml`, в секции `[commit_message]`. Проект может переопределить их в `.sorokin-skills.toml`.

| Ключ | Значение | По умолчанию |
|---|---|---|
| `output` | `text`: title и body, чтобы вставить самому; `command`: готовая команда `git add ... && git commit ...` | `text` |
| `clipboard` | ещё и копировать результат в буфер обмена: команду целиком, а в режиме `text` только title | `false` |
| `closes_footer` | добавлять `Closes #123`, если номер задачи известен | `true` |
| `body_wrap` | переносить body по 72 символа или `0`, чтобы не переносить | `72` |
| `co_authored_by` | строка `Co-Authored-By:`, которую надо добавить, или `""` | `""` |

Режим можно переключить и в самом запросе: «дай команду».

## Пример

```
fix(webhooks): #482 Retry deliveries on 503

Deliveries were dropped for good when the receiver answered 503 once,
which happens during their deploys. The sender now retries three times
with exponential backoff before marking a delivery failed

Retries stay in the worker rather than the queue: the queue's own retry
would reorder deliveries for the same endpoint

Closes #482
```
