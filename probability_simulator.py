#!/usr/bin/env python3
"""Probability Simulator - coin flips, dice rolls and Monte Carlo pi estimation.
Usage: python3 probability_simulator.py coin 1000
       python3 probability_simulator.py dice 1000
       python3 probability_simulator.py pi 10000
       python3 probability_simulator.py --seed 42 coin 1000
       python3 probability_simulator.py        (runs a built-in demo)
"""
import math
import random
import sys


def coin_flips(n, rng):
    heads = sum(1 for _ in range(n) if rng.random() < 0.5)
    return heads, n - heads


def dice_rolls(n, rng):
    counts = {face: 0 for face in range(1, 7)}
    for _ in range(n):
        counts[rng.randint(1, 6)] += 1
    return counts


def estimate_pi(n, rng):
    inside = sum(1 for _ in range(n)
                 if rng.random() ** 2 + rng.random() ** 2 <= 1)
    return 4 * inside / n


def main():
    args = [a for a in sys.argv[1:] if a != "--seed"]
    rng = random.Random()
    if "--seed" in sys.argv:
        try:
            rng.seed(int(sys.argv[sys.argv.index("--seed") + 1]))
        except (ValueError, IndexError):
            print("Error: --seed needs an integer.", file=sys.stderr)
            sys.exit(1)
    if not args:
        print("Probability Simulator - demo (seed 42)")
        print("=" * 40)
        demo = random.Random(42)
        heads, tails = coin_flips(1000, demo)
        print(f"1000 coin flips: heads={heads} ({heads / 10:.1f}%), tails={tails}")
        print(f"Dice rolls (600): {dice_rolls(600, demo)}")
        print(f"Monte Carlo pi (10000 darts): {estimate_pi(10000, demo):.4f} (real pi = {math.pi:.4f})")
        return
    kind = args[0].lower()
    n = int(args[1]) if len(args) > 1 else 1000
    if kind == "coin":
        heads, tails = coin_flips(n, rng)
        print(f"{n} coin flips: heads={heads} ({heads / n * 100:.2f}%), tails={tails} ({tails / n * 100:.2f}%)")
    elif kind == "dice":
        counts = dice_rolls(n, rng)
        print(f"{n} dice rolls:")
        for face in range(1, 7):
            print(f"  {face}: {counts[face]} ({counts[face] / n * 100:.2f}%)")
    elif kind == "pi":
        estimate = estimate_pi(n, rng)
        print(f"Monte Carlo pi with {n} darts: {estimate:.6f}")
        print(f"Real pi: {math.pi:.6f} | Error: {abs(estimate - math.pi):.6f}")
    else:
        print(f"Unknown simulation: {kind}. Use coin, dice or pi.", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
