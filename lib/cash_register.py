class CashRegister:
    """Simulates a cash register for an e-commerce site."""

    def __init__(self, discount=0):
        self.discount = discount
        self.total = 0
        self.items = []
        self.previous_transactions = []

    @property
    def discount(self):
        return self._discount

    @discount.setter
    def discount(self, value):
        # Validate that discount is an integer between 0 and 100 inclusive
        if isinstance(value, int) and not isinstance(value, bool) and 0 <= value <= 100:
            self._discount = value
        else:
            print("Not valid discount")

    def add_item(self, item, price, quantity=1):
        # Update total, append item title quantity times, and record transaction
        self.total = round(self.total + (price * quantity), 2)
        for _ in range(quantity):
            self.items.append(item)
        self.previous_transactions.append({
            "item": item,
            "price": price,
            "quantity": quantity
        })

    def apply_discount(self):
        # Apply discount if set; otherwise print notice
        if self.discount == 0:
            print("There is no discount to apply.")
        else:
            self.total = self.total * (1 - self.discount / 100)
            if self.total.is_integer():
                self.total = int(self.total)
            print(f"After the discount, the total comes to ${self.total}.")

    def void_last_transaction(self):
        # Revert the most recent transaction from total and items
        if self.previous_transactions:
            last_tx = self.previous_transactions.pop()
            self.total = round(self.total - (last_tx["price"] * last_tx["quantity"]), 2)
            for _ in range(last_tx["quantity"]):
                if self.items:
                    self.items.pop()
