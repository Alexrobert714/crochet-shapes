#!/usr/bin/env python3
"""Print crochet rounds for a flat circle or a ball. Standard library only."""
import argparse
import math


def spread(stitches, changes, kind):
    """Say how to work one round, given the stitches in the last round and how many to add or remove."""
    if changes == 0:
        return f"sc in each stitch ({stitches})"
    word, used = ("inc", 1) if kind == "inc" else ("dec", 2)
    plain = stitches - changes * used
    each, extra = divmod(plain, changes)
    if each == 0 and extra == 0:
        return f"{word} x {changes}"
    if extra == 0:
        return f"({each} sc, {word}) x {changes}"
    return f"{plain} sc and {changes} {word}, spaced evenly"


def circle(rounds, start=6):
    counts = [start * r for r in range(1, rounds + 1)]
    out = [(counts[0], f"{start} sc in a magic ring")]
    for before, now in zip(counts, counts[1:]):
        out.append((now, spread(before, now - before, "inc")))
    return out


def ball(rounds, start=6):
    """Stitch counts follow the outline of a ball, assuming a stitch is as tall as it is wide."""
    around = 2 * rounds
    counts = [max(start, round(around * math.sin(math.pi * (r - 0.5) / rounds))) for r in range(1, rounds + 1)]
    out = [(counts[0], f"{counts[0]} sc in a magic ring")]
    for before, now in zip(counts, counts[1:]):
        change = now - before
        out.append((now, spread(before, abs(change), "inc" if change > 0 else "dec")))
    return out


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("shape", choices=["circle", "ball"])
    p.add_argument("rounds", type=int)
    p.add_argument("--start", type=int, default=6, help="stitches in the first round (default 6)")
    a = p.parse_args()
    if a.rounds < 2 or a.start < 4:
        p.error("use at least 2 rounds and 4 starting stitches")
    if a.shape == "ball" and a.rounds < 6:
        p.error("a ball needs at least 6 rounds")
    for i, (total, how) in enumerate((circle if a.shape == "circle" else ball)(a.rounds, a.start), 1):
        print(f"Round {i:>2}: {how}  [{total}]")


if __name__ == "__main__":
    main()
