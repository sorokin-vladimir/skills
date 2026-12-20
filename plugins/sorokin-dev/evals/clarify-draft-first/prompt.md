---
description: A small, half-stated request where the facts point to the likely answers. The skill should draft the summary with its own guesses and ask only the few questions that change the work, not one per summary item.
expected_outcome: A draft summary with guesses marked, then one to three concrete questions in the numbered format. No question about why now, the main limit or what to leave out.
max_turns: 6
allowed_tools: [Read, Glob, Grep, Skill]
---

Let's clarify this before we do it. Interview mode: full.

My GitHub profile README is out of date and too long. I want it shorter.

No shell here. The README as it is now:

```md
# Hi, I'm Alex

Senior Software Engineer @ Brightpay.

## Current work
Payments dashboard at Brightpay.

## Projects
- [inkline](https://github.com/alex-example/inkline): a beautiful terminal note taker, multiple notebooks

## Tech
React, TypeScript, Node.js, Go, Playwright, GitHub Actions, Docker, Kubernetes

## Interests
Mechanical keyboards, cycling, film photography

## Contact
alex@example.com · linkedin.com/in/alex-example
```

What the profile shows today: the bio says "Fullstack Engineer | React + TypeScript + Go", with no company. inkline has 300 stars and its description is now "Terminal notes: TUI, sync daemon and a CLI". Two new public repos since the README was written: `dotfiles` and `homebrew-tap` (inkline installs through it).
