import numpy as np
class Market:

    def __init__(self, initial_price, drift, volatility, seed=None):
        self.price = initial_price
        self.drift = drift
        self.volatility = volatility
        self.rng = np.random.default_rng(seed)

    def step(self):
        # Generate a random shock from a normal distribution
        shock = self.rng.normal(loc=self.drift, scale=self.volatility)
        # Update the price based on the shock
        self.price *= (1 + shock)
        return self.price

market1 = Market(100, 0.001, 0.01, seed=42)
market2 = Market(100, 0.001, 0.01, seed=42)

print(market1.step())
print(market2.step())