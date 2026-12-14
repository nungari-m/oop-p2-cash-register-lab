class CashRegister:
    def __init__(self, discount=0):
        self.total = 0
        self.items = []
        self.previous_transactions = []
        self._discount = 0
        self.discount = discount

    @property
    def discount(self):
        return self._discount

    @discount.setter
    def discount(self, value):
        if isinstance(value, bool) or not isinstance(value, int) or not (0 <= value <= 100):
            print("Not valid discount")
            return
        self._discount = value

    def add_item(self, item, price, quantity=1):
        subtotal = price * quantity
        self.total += subtotal
        self.items.extend([item] * quantity)
        self.previous_transactions.append({
            "item": item,
            "price": price,
            "quantity": quantity,
            "subtotal": subtotal,
        })

    def apply_discount(self):
        if not self.previous_transactions or self.total == 0:
            print("There is no discount to apply.")
            return
        self.total = self.total * (1 - self.discount / 100)
        formatted_total = int(self.total) if self.total == int(self.total) else self.total
        print(f"After the discount, the total comes to ${formatted_total}.")

    def void_last_transaction(self):
        if not self.previous_transactions:
            return
        last = self.previous_transactions.pop()
        self.total -= last["subtotal"]
        for _ in range(last["quantity"]):
            if last["item"] in self.items:
                self.items.remove(last["item"])
