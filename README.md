# Crochet shapes

Works out the stitch count for each round of a flat circle or a ball, so you can size a coaster, a rug or a toy head without hunting for a pattern. One Python file, no packages.

```
$ python3 crochet_shapes.py circle 4
Round  1: 6 sc in a magic ring  [6]
Round  2: inc x 6  [12]
Round  3: (1 sc, inc) x 6  [18]
Round  4: (2 sc, inc) x 6  [24]

$ python3 crochet_shapes.py ball 12
```

`sc` is US single crochet (UK double crochet), `inc` is two stitches in one, and `dec` joins two stitches into one. The number in brackets is the total at the end of the round.

## The maths

**Circle:** each round adds the same number of stitches as round 1. If the edge ruffles you have too many for your tension, and if it cups you have too few. Try `--start 7` or `--start 8` for taller stitches.

**Ball:** each round is a slice of a ball, so its stitch count follows a sine curve: `2 * rounds * sin(pi * (r - 0.5) / rounds)`. It assumes a stitch is as tall as it is wide. Real single crochet is usually a little different, so the ball may come out slightly squashed or stretched.

This is arithmetic, not a tested pattern. Make a small one first, and add stuffing before the last few rounds of a ball.

## New to working in the round?

These MapleHookCrochet guides (my site) cover the hand work: [magic ring](https://maplehookcrochet.com/magic-ring-crochet/), [crochet in the round](https://maplehookcrochet.com/how-to-crochet-in-the-round/) and [why crochet curls](https://maplehookcrochet.com/why-is-my-crochet-curling/).
