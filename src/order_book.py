class OrderBook:
    def __init__(self):
        self.bids = []
        self.asks = []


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
                if quantity >= best_ask_quantity:
                    quantity -= best_ask_quantity
                    self.asks.pop(0)  # Remove the matched ask order
                    
                else:
                    self.asks[0] = (best_ask_price, best_ask_quantity - quantity)
                    quantity = 0
                    

        elif side == 'ask':
            while self.bids and self.get_best_bid() >= price and quantity > 0:
                best_bid_price, best_bid_quantity = self.bids[0]
                if quantity >= best_bid_quantity:
                    quantity -= best_bid_quantity
                    self.bids.pop(0)  # Remove the matched bid order
                    
                else:
                    self.bids[0] = (best_bid_price, best_bid_quantity - quantity)
                    quantity = 0
                    

        if quantity > 0:
            self.add_order(side, price, quantity)  # Add remaining quantity to the order book

        return quantity  # Return the remaining quantity after matching
                      

            # Process the matching order
            

book = OrderBook()

book.asks = [(100.10, 5), (100.20, 10)]
remaining = book.match_order('bid', 100.20, 12)

print("Remaining quantity:", remaining)
print("Bids:", book.bids)
print("Asks:", book.asks)