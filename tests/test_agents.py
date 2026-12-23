from src.agents import Agent
from src.exchange import Exchange
import pytest

def test_agent_buy():
    exchange = Exchange()
    agent = Agent(cash=1000, shares=0, risk_level='moderate', exchange=exchange)
    exchange.place_order('ask', 10, 50)

    # Place a buy order
    remaining_quantity = agent.buy(price=10, quantity=50)
    
    # Check that the remaining quantity is 0 (all shares bought)
    assert remaining_quantity == 0
    
    # Check that the agent's cash and shares have been updated correctly
    assert agent.cash == 1000 - (10 * 50)
    assert agent.shares == 50
    
    # Check that the exchange's order book has recorded the trade
    assert exchange.book.trades == [('bid', 10, 50)]

def test_agent_sell():
    exchange = Exchange()
    agent = Agent(cash=1000, shares=50, risk_level='moderate', exchange=exchange)
    exchange.place_order('bid', 10, 30)

    # Place a sell order
    remaining_quantity = agent.sell(price=10, quantity=30)
    # Check that the remaining quantity is 0 (all shares sold)
    assert remaining_quantity == 0
    
    # Check that the agent's cash and shares have been updated correctly
    assert agent.cash == 1000 + (10 * 30)
    assert agent.shares == 50 - 30
    
    # Check that the exchange's order book has recorded the trade
    assert exchange.book.trades == [('ask', 10, 30)]

def test_agent_insufficient_cash():
    exchange = Exchange()
    agent = Agent(cash=100, shares=0, risk_level='moderate', exchange=exchange)
    
    # Attempt to place a buy order with insufficient cash
    with pytest.raises(ValueError):
        agent.buy(price=10, quantity=20)  # Requires 200 cash, only has 100