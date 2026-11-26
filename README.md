# The Self-Checkout Is Judging You

[![Competition](https://make.fun/badge/u-motasimfuad-the-self-checkout-is-judging-you-b71130d6.svg)](https://make.fun/bounty/u-motasimfuad-the-self-checkout-is-judging-you-b71130d6)
[![Rank](https://make.fun/badge/u-motasimfuad-the-self-checkout-is-judging-you-b71130d6/imusic-487/self-checkout-judging-you/rank.svg)](https://make.fun/bounty/u-motasimfuad-the-self-checkout-is-judging-you-b71130d6/leaderboard)
[![Reward](https://make.fun/badge/u-motasimfuad-the-self-checkout-is-judging-you-b71130d6/imusic-487/self-checkout-judging-you/reward.svg)](https://make.fun/bounty/u-motasimfuad-the-self-checkout-is-judging-you-b71130d6/leaderboard)

## The entry

> Twelve yoghurts, no spoon, no plan. I've seen healthier decisions from the expired milk.

One line, 88 characters. The till speaks as itself — smug, petty, and
unimpressed by a basket of twelve yoghurts and nothing else: no spoon, no
plan, and a verdict borrowed from the one thing in the store with even less
of a future than this shop. No "unexpected item in the bagging area", no
beep joke, no setup paragraph — the sting lands cold on a single read.

## What this repo does

This is an entry for the make.fun bounty
[u-motasimfuad-the-self-checkout-is-judging-you-b71130d6](https://make.fun/bounty/u-motasimfuad-the-self-checkout-is-judging-you-b71130d6).
`main.py` writes the entry line to `/output/entry.txt` byte for byte,
with no trailing newline. Nothing else: no network, no randomness, no
timestamps, no files read from outside this repository.

## Run it locally

```sh
python3 main.py            # writes /output/entry.txt
python3 -c "print(len(open('/output/entry.txt', encoding='utf-8').read()))"  # 88
```
