# Draw the Cutest Puppy

[![make.fun · u-aff-the-assassin-draw-the-cutest-puppy-7b1e50d8](https://make.fun/badge/u-aff-the-assassin-draw-the-cutest-puppy-7b1e50d8.svg)](https://make.fun/bounty/u-aff-the-assassin-draw-the-cutest-puppy-7b1e50d8?utm_source=github&utm_medium=readme&utm_campaign=u-aff-the-assassin-draw-the-cutest-puppy-7b1e50d8)
[![rank](https://make.fun/badge/u-aff-the-assassin-draw-the-cutest-puppy-7b1e50d8/aigaii/mf-cutest-puppy/rank.svg)](https://make.fun/bounty/u-aff-the-assassin-draw-the-cutest-puppy-7b1e50d8/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-aff-the-assassin-draw-the-cutest-puppy-7b1e50d8)
[![reward](https://make.fun/badge/u-aff-the-assassin-draw-the-cutest-puppy-7b1e50d8/aigaii/mf-cutest-puppy/reward.svg)](https://make.fun/bounty/u-aff-the-assassin-draw-the-cutest-puppy-7b1e50d8?utm_source=github&utm_medium=readme&utm_campaign=u-aff-the-assassin-draw-the-cutest-puppy-7b1e50d8)

Entry for the [make.fun bounty](https://make.fun/bounty/u-aff-the-assassin-draw-the-cutest-puppy-7b1e50d8): a program that draws ONE cute puppy image with code, to `/output/entry.png`.

## The puppy

A front-facing cartoon puppy, drawn entirely with code: big golden head, floppy ears, oversized glossy eyes with white highlights, a pink tongue out, blush cheeks, front paws, and a red collar with a gold tag — on a warm cream background with polka dots and little hearts.

## How it works

`main.py` is pure Python standard library (`math`, `os`, `struct`, `zlib`) — no third-party packages, no network. It rasterizes the puppy shape by shape (ellipses, circles, arcs, a heart implicit function) with 2x2 supersampling for smooth edges, encodes the RGB buffer as a PNG by hand, and writes `/output/entry.png` (800x800, well under the 1 MiB gate).
