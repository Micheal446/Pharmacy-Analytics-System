class Medicine:
    def __init__(self, name, buy_price, sell_price, quantity):
        self.name = name
        self.buy_price = buy_price
        self.sell_price = sell_price
        self.quantity = quantity

    def calculate_profit(self):
        return self.sell_price - self.buy_price

