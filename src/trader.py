class Trader:

    def __init__(self, cash, shares):
        self.cash = cash
        self.shares = shares
        self.init_cash = cash 

    def buy(self, price, quantity):
        cost = price * quantity
        if self.cash >= cost and quantity > 0 and price > 0:
            self.shares += quantity
            self.cash -= cost

    def sell(self, price, quantity):
        if self.shares >= quantity and quantity > 0 and price > 0:
            self.shares -= quantity
            self.cash += price * quantity

    def get_portfolio_value(self, price):
        return self.cash + (self.shares * price)
    
    def get_pnl(self, price):
        return self.get_portfolio_value(price) - self.init_cash

    
# Create trader with £1,000 and 0 shares
trader = Trader(1000, 0)

# Check initial values
print("Initial cash:", trader.cash)
print("Initial shares:", trader.shares)

# Buy 10 shares at £20
trader.buy(20, 10)
print("\nAfter buying:")
print("Cash:", trader.cash)
print("Shares:", trader.shares)

# Sell 4 shares at £25
trader.sell(25, 4)
print("\nAfter selling:")
print("Cash:", trader.cash)
print("Shares:", trader.shares)

# Calculate portfolio value at market price £25
print("\nPortfolio value:", trader.get_portfolio_value(25))
print("P&L:", trader.get_pnl(25))

# Test invalid transactions
trader.buy(20, 1000)
trader.sell(25, 1000)

print("\nAfter invalid transactions:")
print("Cash:", trader.cash)
print("Shares:", trader.shares)