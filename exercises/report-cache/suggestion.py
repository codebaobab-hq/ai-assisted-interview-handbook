"""What the assistant suggested. The starter tests pass."""


class Reports:
    def __init__(self):
        self.sales = []
        self.cache = {}
        self.builds = 0  # how many times the slow part ran

    def add_sale(self, account, month, amount):
        self.sales.append((account, month, amount))

    def monthly(self, account, month):
        if month not in self.cache:
            self.cache[month] = self._build(account, month)
        return self.cache[month]

    def _build(self, account, month):
        self.builds += 1
        return [amount for a, m, amount in self.sales if a == account and m == month]
