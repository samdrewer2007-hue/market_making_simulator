import random

from src.exchange import Exchange
from src.market import Market
from src.agents import Agent


class Simulation:
    def __init__(self, initial_price, drift, volatility, num_agents, num_steps):
        self.market = Market(initial_price, drift, volatility)
        self.exchange = Exchange()
        self.agents = [Agent(cash=1000, shares=100, risk_level=random.choice(['conservative', 'moderate', 'aggressive']), exchange=self.exchange) for _ in range(num_agents)]
        self.num_steps = num_steps
        self.price_history = []
        self.trade_history = []

    def run(self):
        num_trades = 0
        for i in range(self.num_steps):
            market_price = self.market.step()
            self.price_history.append(market_price)
            for agent in self.agents:
                agent.act(market_price)
            new_trades = len(self.exchange.book.trades) - num_trades
            if new_trades > 0:
                self.trade_history.append((i, self.exchange.book.trades[-new_trades:]))
                num_trades += new_trades

simulation = Simulation(initial_price=100, drift=0.01, volatility=0.02, num_agents=20, num_steps=100)
simulation.run()
print("Price History:", simulation.price_history)
print("Trade History:", simulation.trade_history)
print(len(simulation.price_history))
print(len(simulation.trade_history))