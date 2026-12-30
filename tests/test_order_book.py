from src.order_book import OrderBook
import pytest

def test_bid_sort():
    book = OrderBook()
    book.add_order('bid', 100.00, 5, None)
    book.add_order('bid', 99.90, 10, None)
    book.add_order('bid', 100.50, 2, None)
    assert book.bids == [(100.5, 2, None), (100.0, 5, None), (99.9, 10, None)]

def test_ask_sort():
    book = OrderBook()
    book.add_order('ask', 100.00, 5, None)
    book.add_order('ask', 100.10, 10, None)
    book.add_order('ask', 99.90, 2, None)
    assert book.asks == [(99.9, 2, None), (100.0, 5, None), (100.1, 10, None)]

def test_best_bid_ask():
    book = OrderBook()
    book.add_order('bid', 100.00, 5, None)
    book.add_order('bid', 99.90, 10, None)
    book.add_order('ask', 100.10, 5, None)
    book.add_order('ask', 100.20, 10, None)
    assert book.get_best_bid() == 100.00
    assert book.get_best_ask() == 100.10

def test_full_fill():
    book = OrderBook()
    book.add_order('ask', 100.10, 5, None)
    remaining_quantity = book.match_order('bid', 100.10, 5, None)
    assert remaining_quantity == 0
    assert len(book.trades) == 1
    assert book.asks == []
    assert book.trades == [('bid', 100.10, 5, None, None)]

def test_partial_fill():
    book = OrderBook()
    book.add_order('ask', 100.10, 10, None)
    remaining_quantity = book.match_order('bid', 100.10, 4, None)
    assert remaining_quantity == 0
    assert len(book.trades) == 1
    assert book.asks == [(100.10, 6, None)]
    assert book.trades == [('bid', 100.10, 4, None, None)]

def test_spread():
    book = OrderBook()
    book.add_order('bid', 100.00, 5, None)
    book.add_order('ask', 100.10, 5, None)
    assert book.get_spread() == pytest.approx(0.10)


def test_no_orders():
    book = OrderBook()
    assert book.get_best_bid() is None
    assert book.get_best_ask() is None
    assert book.get_spread() is None    

def test_multiple_price_levels():
    book = OrderBook()
    book.add_order('bid', 100.00, 5, None)
    book.add_order('bid', 99.90, 10, None)
    book.add_order('ask', 100.10, 5, None)
    book.add_order('ask', 100.20, 10, None)

    remaining_quantity = book.match_order('bid', 100.20, 8, None)
    assert remaining_quantity == 0
    assert len(book.trades) == 2
    assert book.asks == [(100.20, 7, None)]
    assert book.trades == [('bid', 100.10, 5, None, None), ('bid', 100.20, 3, None, None)]

def test_sell_full_fill():
    book = OrderBook()
    book.add_order('bid', 100.00, 5, None)
    remaining_quantity = book.match_order('ask', 100.00, 5, None)
    assert remaining_quantity == 0
    assert len(book.trades) == 1
    assert book.bids == []
    assert book.trades == [('ask', 100.00, 5, None, None)]

def test_sell_partial_fill():
    book = OrderBook()
    book.add_order('bid', 100.00, 10, None)
    remaining_quantity = book.match_order('ask', 100.00, 4, None)
    assert remaining_quantity == 0
    assert len(book.trades) == 1
    assert book.bids == [(100.00, 6, None)]
    assert book.trades == [('ask', 100.00, 4, None, None)]

def test_unmatched_order():
    book = OrderBook()
    book.add_order('bid', 100.00, 5, None)
    remaining_quantity = book.match_order('ask', 100.10, 5, None)
    assert remaining_quantity == 5
    assert len(book.trades) == 0
    assert book.bids == [(100.00, 5, None)]
    assert book.asks == [(100.10, 5, None)]