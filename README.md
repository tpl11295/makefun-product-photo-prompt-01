# The Product Photo Prompt Formula

[![make.fun](https://make.fun/badge/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b.svg)](https://make.fun/c/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b)
[![rank](https://make.fun/badge/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b/tpl11295/makefun-product-photo-prompt-01/rank.svg)](https://make.fun/c/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b)
[![reward](https://make.fun/badge/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b/tpl11295/makefun-product-photo-prompt-01/reward.svg)](https://make.fun/c/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b)

An entry for the [make.fun bounty "The Product Photo Prompt Formula"](https://make.fun/c/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b).

## The formula

One reusable fill-in prompt formula that turns any small product into a
studio-quality e-commerce photo, plus one filled example — 71 words in all.
Every photographic decision is locked as a slot with an opinionated default
and a fallback choice: angle (45° three-quarter or top-down), lens (85mm f/8
or 50mm f/5.6), light (softbox 45° left, 5600K, or window light), background
(seamless coloured paper), style (minimal premium, square 1:1 crop, one soft
shadow). Only three slots ever change: product, surface, colour.

## How it runs

`main.py` (Python 3.13, standard library only) writes the formula to
`/output/entry.txt`. The program runs with no network and writes the same
bytes on every run.

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```
