class OrderBook:
    def __init__(self):
        self.bids = []
        self.asks = []
        self.trades = [] # trade history


    def add_order(self, side, price, quantity):
        if side == 'bid':
            self.bids.append((price, quantity))
            self.bids.sort(key=lambda x: x[0], reverse=True)  # Sort bids in descending order
        elif side == 'ask':
            self.asks.append((price, quantity))
            self.asks.sort(key=lambda x: x[0])  # Sort asks in ascending order

    def get_best_bid(self):
        if self.bids:
            return self.bids[0][0]  # Return the price of the best bid
        else:
            return None

    def get_best_ask(self):
        if self.asks:
            return self.asks[0][0]  # Return the price of the best ask
        else:
            return None

    def get_spread(self):
        best_bid = self.get_best_bid()
        best_ask = self.get_best_ask()
        if best_bid is not None and best_ask is not None:
            return best_ask - best_bid  # Return the spread
        else:
            return None


    def match_order(self, side, price, quantity):
        if side == 'bid':
            while self.asks and self.get_best_ask() <= price and quantity > 0:
                best_ask_price, best_ask_quantity = self.asks[0]
                trade_quantity = min(quantity, best_ask_quantity)
                remaining_quantity = best_ask_quantity - trade_quantity
                
                quantity -= trade_quantity
                if remaining_quantity == 0:
                    self.asks.pop(0)  # Remove the matched ask order
                    self.trades.append(('bid', best_ask_price, trade_quantity))
                else:
                    self.asks[0] = (best_ask_price, remaining_quantity)
                    self.trades.append(('bid', best_ask_price, trade_quantity))
                
                    

        elif side == 'ask':
            while self.bids and self.get_best_bid() >= price and quantity > 0:
                best_bid_price, best_bid_quantity = self.bids[0]
                trade_quantity = min(quantity, best_bid_quantity)
                remaining_quantity = best_bid_quantity - trade_quantity
                quantity -= trade_quantity
                if remaining_quantity == 0:
                    self.bids.pop(0)  # Remove the matched bid order
                    self.trades.append(('ask', best_bid_price, trade_quantity))
                else:
                    self.bids[0] = (best_bid_price, remaining_quantity)
                    self.trades.append(('ask', best_bid_price, trade_quantity))
                    

        if quantity > 0:
            self.add_order(side, price, quantity)  # Add remaining quantity to the order book

        return quantity  # Return the remaining quantity after matching
                      

            # Process the matching order
            

book = OrderBook()
book.add_order('bid', 100.00, 5)
book.add_order('bid', 99.90, 10)

remaining = book.match_order('ask', 99.90, 8)

print(remaining)
print(book.bids)
print(book.trades)