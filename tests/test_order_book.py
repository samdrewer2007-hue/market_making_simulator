from src.order_book import OrderBook

def test_bid_sort():
    book = OrderBook()
    book.add_order('bid', 100.00, 5)
    book.add_order('bid', 99.90, 10)
    book.add_order('bid', 100.50, 2)
    assert book.bids == [(100.5, 2), (100.0, 5), (99.9, 10)]