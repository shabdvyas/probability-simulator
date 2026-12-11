# Probability Simulator

![Python](https://img.shields.io/badge/Python-3.8%2B-blue) ![License](https://img.shields.io/badge/License-MIT-green) ![CLI](https://img.shields.io/badge/Type-CLI-orange)

A command-line simulator that demonstrates probability in action — coin flips, dice rolls and estimating pi with the Monte Carlo method.

## Features

- Coin-flip simulation with heads/tails percentages
- Dice-roll simulation with per-face frequencies
- Monte Carlo estimation of pi with error vs the real value
- `--seed` flag for reproducible results
- Built-in demo when run with no arguments

## How to Run

```bash
python3 probability_simulator.py coin 1000
python3 probability_simulator.py dice 1000
python3 probability_simulator.py pi 10000
python3 probability_simulator.py --seed 42 coin 1000
python3 probability_simulator.py
```

## Example Output

```
Probability Simulator - demo (seed 42)
========================================
1000 coin flips: heads=480 (48.0%), tails=520
Monte Carlo pi (10000 darts): 3.1260 (real pi = 3.1416)
```

## Author

**Shabd Vyas**
