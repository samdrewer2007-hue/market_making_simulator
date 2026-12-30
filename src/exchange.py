from src.order_book import OrderBook



class Exchange:
    def __init__(self):
        self.book = OrderBook()  # Initialize the order book

    def place_order(self, side, price, quantity, agent):
        if quantity <= 0:
            raise ValueError("Quantity must be positive.")
        if side not in ['bid', 'ask']:
            raise ValueError("Side must be either 'bid' or 'ask'.")
        if price <= 0:
            raise ValueError("Price must be positive.")

        previous_trades = len(self.book.trades)
        remaining_quantity = self.book.match_order(side, price, quantity, agent)
        new_trades = self.book.trades[previous_trades:]
        for trade in new_trades:
            side, trade_price, trade_quantity, incoming_agent, resting_agent = trade

            if side == 'bid':
                buyer = incoming_agent
                seller = resting_agent
            else:
                seller = incoming_agent
                buyer = resting_agent

            buyer.cash -= trade_quantity * trade_price
            buyer.shares += trade_quantity
            seller.cash += trade_quantity * trade_price
            seller.shares -= trade_quantity
        return remaining_quantity  # Return the remaining quantity after matching