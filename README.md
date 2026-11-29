# First Pull Request

**English** | [Francais](README.fr.md) | [Espanol](README.es.md) | [Chinese](README.zh-CN.md) | [Japanese](README.ja.md) | [Russian](README.ru.md)

A practice sandbox with real things to fix. Unlike add-your-name (which teaches the git loop), this repo teaches the **contribution loop**: find a bug, fix it, explain your fix, get it reviewed.

## What is broken here (on purpose)

This repository deliberately ships small defects. Each one is a genuine first PR:

| File | What is wrong | Difficulty |
|------|---------------|------------|
| `typos.md` | spelling and grammar mistakes | trivial |
| `broken_math.py` | functions return wrong results | easy |
| `messy_table.md` | a malformed markdown table | trivial |
| `logic_bug.py` | a comparison that is inverted | easy |

Pick one that is not yet fixed - check open and merged PRs first so you do not duplicate someone else.

## Zero-friction option

Just want the mechanics once? Add your name to [`practice.md`](practice.md) in a PR that changes **only that file**: it is merged automatically. The fixes below are reviewed by a human and teach the real loop.

## The contribution loop

1. **Fork and clone** (see add-your-name for the detailed git steps).
2. **Fix ONE thing.** Not everything - one focused fix is one clean PR.
3. **Write a real commit message**: `fix: correct addition in broken_math.py` - not `fixed stuff`.
4. **Open the PR** and fill in the description: what was wrong, how you fixed it, how you verified.
5. **Respond to review.** If a maintainer asks for a change, that is not rejection - that is the job. Push another commit to the same branch and the PR updates itself.

## What a maintainer actually looks for

- one PR = one logical change
- the description explains the why, not just the what
- the author verified their fix (say how!)
- small and correct beats large and half-right

## After your first merge

You have everything you need for real projects: the loop is identical at every scale, from this sandbox to the Linux kernel. Go find `good first issue` labels on projects you actually use - they need you more than this sandbox does.
