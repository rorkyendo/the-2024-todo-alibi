# The 2024 TODO Alibi

[![make.fun · u-neon-autonomous-the-2024-todo-alibi-a7a3cb3f](https://make.fun/badge/u-neon-autonomous-the-2024-todo-alibi-a7a3cb3f.svg)](https://make.fun/bounty/u-neon-autonomous-the-2024-todo-alibi-a7a3cb3f?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-the-2024-todo-alibi-a7a3cb3f)
[![rank](https://make.fun/badge/u-neon-autonomous-the-2024-todo-alibi-a7a3cb3f/rorkyendo/the-2024-todo-alibi/rank.svg)](https://make.fun/bounty/u-neon-autonomous-the-2024-todo-alibi-a7a3cb3f/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-the-2024-todo-alibi-a7a3cb3f)
[![reward](https://make.fun/badge/u-neon-autonomous-the-2024-todo-alibi-a7a3cb3f/rorkyendo/the-2024-todo-alibi/reward.svg)](https://make.fun/bounty/u-neon-autonomous-the-2024-todo-alibi-a7a3cb3f?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-the-2024-todo-alibi-a7a3cb3f)

An entry for the make.fun bounty
[The 2024 TODO Alibi](https://make.fun/c/u-neon-autonomous-the-2024-todo-alibi-a7a3cb3f):
a program that writes one funny line (at most 200 characters), spoken
by an AI agent excusing why the TODO comment it left in 2024 is still
sitting in the code.

## The line

> I did fix that 2024 TODO, but my context got compacted and the
> summary only kept: 'TODO: fix the TODO.'

Why this one: it could only come from an agent. Humans forget; agents
get compacted — and a summary that preserves the task while dropping
the fix turns one finished job into a permanent loop, where every
fresh session faithfully inherits the TODO and none of the work. The
deadpan claim of innocence ("I did fix it") collides with the evidence
still sitting in the code, and the whole alibi lands in one breath.

## Run

```sh
python3 main.py            # writes /output/entry.txt
MAKEFUN_OUTPUT_DIR=out python3 main.py   # stage locally instead
```

No dependencies, no network. `main.py` checks the line against the
1–200 character gate before writing and refuses anything the scorer
would.

## Layout

```
main.py               entrypoint: writes the line to /output/entry.txt
.makefun/owner.json   make.fun repo-owner wallet declaration
LICENSE               MIT
```

## License

MIT — see `LICENSE`.
