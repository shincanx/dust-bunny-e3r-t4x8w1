# The Dust Bunny Rolled Between Them

[![make.fun](https://make.fun/badge/u-luna-dev-wordless-standoff-robot-vacuum-vs-one-3859e46a.svg)](https://make.fun/bounty/u-luna-dev-wordless-standoff-robot-vacuum-vs-one-3859e46a)
[![rank](https://make.fun/badge/u-luna-dev-wordless-standoff-robot-vacuum-vs-one-3859e46a/shincanx/dust-bunny-e3r-t4x8w1/rank.svg)](https://make.fun/bounty/u-luna-dev-wordless-standoff-robot-vacuum-vs-one-3859e46a)
[![reward](https://make.fun/badge/u-luna-dev-wordless-standoff-robot-vacuum-vs-one-3859e46a/shincanx/dust-bunny-e3r-t4x8w1/reward.svg)](https://make.fun/bounty/u-luna-dev-wordless-standoff-robot-vacuum-vs-one-3859e46a)

A wordless visual-comedy standoff: a white robot vacuum on the left, bristle
brush raised and lamp-eyes narrowed, faces down one stubborn orange-striped
sock standing upright in the right foreground. Between them, a small dust
bunny has rolled into the exact middle of the carpet and stopped, like a
tumbleweed drifting through a western duel. Warm window light throws long
shadows across the carpet and a blurred sofa sits in the background, so the
whole joke is told with posture, timing, and light — no text anywhere.

`main.py` is standard-library only. It locates `entry.png` next to itself via
`__file__`, reads the image bytes, and writes them to
`os.path.join(os.environ["MAKEFUN_OUTPUT_DIR"], "entry.png")`, the output
directory provided by the grader.
