"""
Black-Scholes option pricer. 
Prices European call and put options using the Black-Scholes formula.
        C=  SN(d1) - Ke^(-rt)N(d2)
        where N = cumulative distribution function of the standard normal distribution

Inputs: 
    S = current stock price
    K = strike price
    r = risk-free interest rate
    T = time to expiration (frac of a year)
    sigma = volatility of the stock

Returns: 
    C = call option price
    P = put option price
"""

import math
from scipy.stats import norm

def black_scholes_call(S, K, r, T, sigma):
    """
    Parameters:
    S : Current stock price
    K : Strike price
    r : Risk-free interest rate (float)
    T : Time to expiration (in years)
    sigma : Volatility of the stock (float)
    Returns:
    C : Call option price
    """
    d1 = (math.log(S / K) + (r * T + 0.5 *sigma ** 2 *T))/(sigma * math.sqrt(T))
    d2 = d1 - (sigma * math.sqrt(T))
    C = (S * norm.cdf(d1) - K * math.exp(-r * T) * norm.cdf(d2))
    return C

def black_scholes_put(S, K, r, T, sigma):
    """
    Parameters:
    S : Current stock price
    K : Strike price
    r : Risk-free interest rate (float)
    T : Time to expiration (in years)
    sigma : Volatility of the stock (float)
    Returns:
    P : Put option price
    """
    d1 = (math.log(S / K) + (r * T + 0.5 *sigma ** 2 *T))/(sigma * math.sqrt(T))
    d2 = d1 - (sigma * math.sqrt(T))
    P = (K * math.exp(-r *T)) * norm.cdf(-d2) - S * norm.cdf(-d1)
    return P

if __name__ == "__main__":
    # Textbook case: S=100, K=100, T=1, r=0.05, sigma=0.20
    print("Call S&P", black_scholes_call(769.35, 769, 0.0384, 0.09041, 0.103295)) #S&P 500 (July30-Aug28 2026)
    print("Call", black_scholes_call(100, 100, 0.05, 1, 0.20))
    print("Put", black_scholes_put(100, 100, 0.05, 1, 0.20))
