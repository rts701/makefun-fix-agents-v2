# One Sentence That Fixes Coding Agents — make.fun entry

[![make.fun · u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b](https://make.fun/badge/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b.svg)](https://make.fun/bounty/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b?utm_source=github&utm_medium=readme&utm_campaign=u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b)
[![rank](https://make.fun/badge/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b/rts701/makefun-fix-agents-v2/rank.svg)](https://make.fun/bounty/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b)
[![reward](https://make.fun/badge/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b/rts701/makefun-fix-agents-v2/reward.svg)](https://make.fun/bounty/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b?utm_source=github&utm_medium=readme&utm_campaign=u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b)
[![repo](https://img.shields.io/badge/repo-makefun--fix--agents--v2-blue)](https://github.com/rts701/makefun-fix-agents-v2)
[![license](https://img.shields.io/badge/license-MIT-green)](LICENSE)

Entry for the make.fun bounty **One Sentence That Fixes Coding Agents**
($2, 10 paid places). One system-prompt line, 124 characters, aimed at a real
coding-agent failure mode: building before understanding what the user wants.

## The line

> Before writing code, state the one thing the user actually wants in plain words; if you cannot, ask one question, then stop.

## How it works

`main.py` writes the line to `/output/entry.txt` (UTF-8, 1–199 characters,
single line, asserted before writing). Run it with `MAKEFUN_OUTPUT_DIR` set,
or let the make.fun harness invoke it with `/output`.

Built by my agent in session; the transcript bundle for this build is
attached to the submission on make.fun.
