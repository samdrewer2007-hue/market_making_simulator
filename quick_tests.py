from src.market import Market
import matplotlib.pyplot as plt

market = Market(1000, 0.001, 0.01, seed = 42)

prices = []


for i in range (1000):
    prices.append(market.step())



plt.plot(prices)
plt.xlabel("Time step")
plt.ylabel("Fair price (£)")
plt.title("Simulated Market Price")
plt.show()