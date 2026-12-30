from src.agents import Agent
from src.exchange import Exchange
import pytest

def test_agent_buy():
    exchange = Exchange()
    buyer = Agent(cash=1000, shares=0, risk_level='moderate', exchange=exchange)
    seller = Agent(cash=1000, shares=50, risk_level='moderate', exchange=exchange)
    exchange.place_order('ask', 10, 50, seller)

    # Place a buy order
    remaining_quantity = buyer.buy(price=10, quantity=50)
    
    # Check that the remaining quantity is 0 (all shares bought)
    assert remaining_quantity == 0
    
    # Check that the agent's cash and shares have been updated correctly
    assert buyer.cash == 1000 - (10 * 50)
    assert buyer.shares == 50
    assert seller.cash == 1500
    assert seller.shares == 0
    
    # Check that the exchange's order book has recorded the trade
    assert exchange.book.trades == [('bid', 10, 50, buyer, seller)]

def test_agent_sell():
    exchange = Exchange()
    seller = Agent(cash=1000, shares=50, risk_level='moderate', exchange=exchange)
    buyer = Agent(cash=1000, shares=0, risk_level='moderate', exchange=exchange)
    exchange.place_order('bid', 10, 30, buyer)

    # Place a sell order
    remaining_quantity = seller.sell(price=10, quantity=30)
    print(exchange.book.trades)
    print("Seller:", seller.cash, seller.shares)
    print("Buyer:", buyer.cash, buyer.shares)
    # Check that the remaining quantity is 0 (all shares sold)
    assert remaining_quantity == 0
    
    # Check that the agent's cash and shares have been updated correctly
    assert seller.cash == 1000 + (10 * 30)
    assert seller.shares == 50 - 30
    assert buyer.cash == 700
    assert buyer.shares == 30
    # Check that the exchange's order book has recorded the trade
    assert exchange.book.trades == [('ask', 10, 30, seller, buyer)]
    

def test_agent_insufficient_cash():
    exchange = Exchange()
    agent = Agent(cash=100, shares=0, risk_level='moderate', exchange=exchange)
    
    # Attempt to place a buy order with insufficient cash
    with pytest.raises(ValueError):
        agent.buy(price=10, quantity=20)  # Requires 200 cash, only has 100

def test_agent_insufficient_shares():
    exchange = Exchange()
    agent = Agent(cash=1000, shares=10, risk_level='moderate', exchange=exchange)
    
    # Attempt to place a sell order with insufficient shares
    with pytest.raises(ValueError):
        agent.sell(price=10, quantity=20)  # Only has 10 shares, trying to sell 20

def test_buy(monkeypatch):
    exchange = Exchange()
    buyer = Agent(cash=1000, shares=0, risk_level='moderate', exchange=exchange)
    seller = Agent(cash=1000, shares=50, risk_level='moderate', exchange=exchange)
    exchange.place_order('ask', 10, 50, seller)

    # Place a buy order
    monkeypatch.setattr('src.agents.random.choice', lambda x: 'buy')
    monkeypatch.setattr('src.agents.random.randint', lambda a, b: 10)  # Force order size to 10

    remaining_quantity = buyer.act(price=10)
    # Check that the remaining quantity is 0 (all shares bought)
    assert remaining_quantity == 0
    
    # Check that the agent's cash and shares have been updated correctly
    assert buyer.cash == 1000 - (10 * 10)
    assert buyer.shares == 10
    assert seller.cash == 1100
    assert seller.shares == 40
    
    # Check that the exchange's order book has recorded the trade
    assert exchange.book.trades == [('bid', 10, 10, buyer, seller)]

def test_sell(monkeypatch):
    exchange = Exchange()
    seller = Agent(cash=1000, shares=50, risk_level='moderate', exchange=exchange)
    buyer = Agent(cash=1000, shares=0, risk_level='moderate', exchange=exchange)
    exchange.place_order('bid', 10, 10, buyer)

    # Place a sell order
    monkeypatch.setattr('src.agents.random.choice', lambda x: 'sell')
    monkeypatch.setattr('src.agents.random.randint', lambda a, b: 10)  # Force order size to 10

    remaining_quantity = seller.act(price=10)
    # Check that the remaining quantity is 0 (all shares sold)
    assert remaining_quantity == 0
    
    # Check that the agent's cash and shares have been updated correctly
    assert seller.cash == 1000 + (10 * 10)
    assert seller.shares == 50 - 10
    
    # Check that the exchange's order book has recorded the trade
    assert exchange.book.trades == [('ask', 10, 10, seller, buyer)]
    assert buyer.cash == 900
    assert buyer.shares == 10

def test_hold(monkeypatch):
    exchange = Exchange()
    agent = Agent(cash=1000, shares=50, risk_level='moderate', exchange=exchange)

    # Force the agent to hold
    monkeypatch.setattr('src.agents.random.choice', lambda x: 'hold')

    remaining_quantity = agent.act(price=10)
    # Check that the remaining quantity is None (no action taken)
    assert remaining_quantity is None
    
    # Check that the agent's cash and shares remain unchanged
    assert agent.cash == 1000
    assert agent.shares == 50
    
    # Check that the exchange's order book has no new trades
    assert exchange.book.trades == []