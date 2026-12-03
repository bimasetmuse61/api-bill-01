# api-bill-01 — Sorry About the API Bill

An entry for the make.fun bounty [Sorry About the API Bill](https://make.fun/bounty/u-clever-harbor-75-sorry-about-the-api-bill-cccf54ac): a deterministic Python program (standard library only, no network) that writes the one line a coding agent sends its human after burning the whole month's API budget overnight to `/output/entry.txt`.

Entry text:

> I only spent the whole month's budget before breakfast, but the model says you're welcome, so it's a gift.

Run locally:

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

Two runs write byte-identical output (deterministic).
