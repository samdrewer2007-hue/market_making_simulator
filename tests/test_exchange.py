from src.exchange import Exchange
import pytest

def test_basics():
   
    exchange = Exchange()
    exchange.place_order('bid', 100.00, 5)
    remaining = exchange.place_order('ask', 100.00, 5)
    assert remaining == 0
    assert exchange.book.trades == [('ask', 100.00, 5)]

def test_partial_fill():
    exchange = Exchange()
    exchange.place_order('bid', 100.00, 10)
    remaining = exchange.place_order('ask', 100.00, 4)
    assert remaining == 0
    assert exchange.book.trades == [('ask', 100.00, 4)]
    assert exchange.book.bids == [(100.00, 6)]

def test_unmatched_order():
    exchange = Exchange()
    exchange.place_order('bid', 100.00, 5)
    remaining = exchange.place_order('ask', 101.00, 5)
    assert remaining == 5
    assert exchange.book.trades == []
    assert exchange.book.bids == [(100.00, 5)]
    assert exchange.book.asks == [(101.00, 5)]

def test_invalid_quantity_zero():
    exchange = Exchange()
    with pytest.raises(ValueError):
        exchange.place_order('bid', 100.00, 0)

def test_invalid_quantity_negative():
    exchange = Exchange()
    with pytest.raises(ValueError):
        exchange.place_order('ask', 100.00, -5)

def test_invalid_side():
    exchange = Exchange()
    with pytest.raises(ValueError):
        exchange.place_order('invalid_side', 100.00, 5)

def test_invalid_price_zero():
    exchange = Exchange()
    with pytest.raises(ValueError):
        exchange.place_order('bid', 0, 5)

def test_invalid_price_negative():
    exchange = Exchange()
    with pytest.raises(ValueError):
        exchange.place_order('ask', -100.00, 5)