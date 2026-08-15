# Black-Scholes Option Pricer

A closed-form Black-Scholes pricer for European call and put options, written in Python.

## What it does
Prices European calls and puts using the Black-Scholes formula:

    C = S·N(d1) − K·e^(−rT)·N(d2)

Inputs: spot price (S), strike (K), risk-free rate (r), time to expiry in years (T), and volatility (sigma).

## Usage
Prints the call and put price for a standard test case (S=100, K=100, T=1, r=0.05, sigma=0.20), which return 10.4506 and 5.5735.

## Planned extensions
This project is built to grow alongside my coursework:
- **Put-call parity self-test** — verify C − P = S − K·e^(−rT)
- **The Greeks** (delta, gamma, vega) — option sensitivities
- **Monte Carlo pricing** — after Probability Theory
- **Finite-difference PDE solver** — after my Numerical PDE course
