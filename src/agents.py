import random


class Agent:
    def __init__(self, cash, shares, risk_level, exchange):
        self.cash = cash
        self.shares = shares
        self.risk_level = risk_level
        self.exchange = exchange


    def get_buy_order_size(self, price):
        if price <= 0:
            raise ValueError("Price must be positive.")
        # Determine order size based on risk level and current holdings
        if self.risk_level == 'conservative':
            return min(self.cash // price, random.randint(1, 10))  # Limit to 10 shares for low risk
        elif self.risk_level == 'moderate':
            return min(self.cash // price, random.randint(1, 50))  # Limit to 50 shares for medium risk
        elif self.risk_level == 'aggressive':
            return min(self.cash // price, random.randint(1, 100))  # Limit to 100 shares for high risk
        else:
            raise ValueError("Invalid risk level")

    def get_sell_order_size(self):
        if self.shares <= 0:
            raise ValueError("Shares must be positive.")
        # Determine order size based on risk level and current holdings
        if self.risk_level == 'conservative':
            return min(self.shares, random.randint(1, 10))  # Limit to 10 shares for low risk
        elif self.risk_level == 'moderate':
            return min(self.shares, random.randint(1, 50))  # Limit to 50 shares for medium risk
        elif self.risk_level == 'aggressive':
            return min(self.shares, random.randint(1, 100))  # Limit to 100 shares for high risk
        else:
            raise ValueError("Invalid risk level")




    def buy(self, price, quantity):
        if quantity <= 0:
            raise ValueError("Quantity must be positive.")
        if price <= 0:
            raise ValueError("Price must be positive.")
        if self.cash < price * quantity:
            raise ValueError("Insufficient cash to place buy order.")
    
        previous_trades = len(self.exchange.book.trades)
    
        remaining_quantity = self.exchange.place_order('bid', price, quantity)
        
        new_trades = self.exchange.book.trades[previous_trades:]
        for trade in new_trades:
            side, trade_price, trade_quantity = trade
            self.cash -= trade_quantity * trade_price
            self.shares += trade_quantity

        return remaining_quantity



    def sell(self, price, quantity):
        if quantity <= 0:
            raise ValueError("Quantity must be positive.")
        if price <= 0:
            raise ValueError("Price must be positive.")
        if self.shares < quantity:
            raise ValueError("Insufficient shares to place sell order.")
    
        previous_trades = len(self.exchange.book.trades)
    
        remaining_quantity = self.exchange.place_order('ask', price, quantity)
        
        new_trades = self.exchange.book.trades[previous_trades:]
        for trade in new_trades:
            side, trade_price, trade_quantity = trade
            self.cash += trade_quantity * trade_price
            self.shares -= trade_quantity

        return remaining_quantity

    def act(self, price):
        if price <= 0:
            raise ValueError('Price must be positive')
        status = random.choice(['buy', 'sell', 'hold'])
        if status == 'buy':
            order_size = self.get_buy_order_size(price)
            if order_size > 0:
                trade = self.buy(price, order_size)
            else:
                trade = None  # Do nothing if size = 0
        elif status == 'sell':
            order_size = self.get_sell_order_size()
            if order_size > 0:
                trade = self.sell(price, order_size)
            else:
                trade = None  # Do nothing if size = 0
                     
        elif status == 'hold':  
            trade = None  # Do nothing
        return trade