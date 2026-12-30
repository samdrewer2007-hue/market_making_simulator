from src.exchange import Exchange
from src.agents import Agent
import pytest

def test_basics():
    exchange = Exchange()
    buyer = Agent(cash=1000, shares=0, risk_level='moderate', exchange=exchange)
    seller = Agent(cash=1000, shares=50, risk_level='moderate', exchange=exchange)
    exchange = Exchange()
    exchange.place_order('bid', 100.00, 5, buyer)
    remaining = exchange.place_order('ask', 100.00, 5, seller)
    assert remaining == 0
    assert exchange.book.trades == [('ask', 100.00, 5, seller, buyer)]

def test_partial_fill():
    exchange = Exchange()
    buyer = Agent(cash=1000, shares=0, risk_level='moderate', exchange=exchange)
    seller = Agent(cash=1000, shares=50, risk_level='moderate', exchange=exchange)
    exchange = Exchange()
    exchange.place_order('bid', 100.00, 10, buyer)
    remaining = exchange.place_order('ask', 100.00, 4, seller)
    assert remaining == 0
    assert exchange.book.trades == [('ask', 100.00, 4, seller, buyer)]
    assert exchange.book.bids == [(100.00, 6, buyer)]

def test_unmatched_order():
    exchange = Exchange()
    exchange.place_order('bid', 100.00, 5, None)
    remaining = exchange.place_order('ask', 101.00, 5, None)
    assert remaining == 5
    assert exchange.book.trades == []
    assert exchange.book.bids == [(100.00, 5, None)]
    assert exchange.book.asks == [(101.00, 5, None)]

def test_invalid_quantity_zero():
    exchange = Exchange()
    with pytest.raises(ValueError):
        exchange.place_order('bid', 100.00, 0, None)

def test_invalid_quantity_negative():
    exchange = Exchange()
    with pytest.raises(ValueError):
        exchange.place_order('ask', 100.00, -5, None)

def test_invalid_side():
    exchange = Exchange()
    with pytest.raises(ValueError):
        exchange.place_order('invalid_side', 100.00, 5, None)

def test_invalid_price_zero():
    exchange = Exchange()
    with pytest.raises(ValueError):
        exchange.place_order('bid', 0, 5, None)

def test_invalid_price_negative():
    exchange = Exchange()
    with pytest.raises(ValueError):
        exchange.place_order('ask', -100.00, 5, None)