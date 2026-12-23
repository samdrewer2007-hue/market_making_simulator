from src.order_book import OrderBook



class Exchange:
    def __init__(self):
        self.book = OrderBook()  # Initialize the order book

    def place_order(self, side, price, quantity):
        if quantity <= 0:
            raise ValueError("Quantity must be positive.")
        if side not in ['bid', 'ask']:
            raise ValueError("Side must be either 'bid' or 'ask'.")
        if price <= 0:
            raise ValueError("Price must be positive.")
        remaining_quantity = self.book.match_order(side, price, quantity)
        return remaining_quantity  # Return the remaining quantity after matching