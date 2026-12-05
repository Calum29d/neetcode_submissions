class StockSpanner:

    def __init__(self):
        self.stack = []
        

    def next(self, price: int) -> int:
        span = 1

        if not self.stack:
            self.stack.append((price, span))
            return 1
        
        # while there are days on the stack and the top of the stack's price is <= to the cur price
        while self.stack and self.stack[-1][0] <= price:
            # add each days span to the current days span
            span += self.stack.pop()[1] 
        self.stack.append((price, span))

        return span
        



# Your StockSpanner object will be instantiated and called as such:
# obj = StockSpanner()
# param_1 = obj.next(price)