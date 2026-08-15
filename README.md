# Black-Scholes Option Pricer

A closed-form Black-Scholes pricer for European call and put options, written in Python.

## What it does
Prices European calls and puts using the Black-Scholes formula:

    C = S·N(d1) − K·e^(−rT)·N(d2)

Inputs: spot price (S), strike (K), risk-free rate (r), time to expiry in years (T), and volatility (sigma).

## Usage# black_scholes_pricer
