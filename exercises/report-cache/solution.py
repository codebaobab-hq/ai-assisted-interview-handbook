"""One worked answer. Try the exercise before you read it."""


class Reports:
    def __init__(self):
        self.sales = []
        self.cache = {}
        self.builds = 0  # how many times the slow part ran

    def add_sale(self, account, month, amount):
        self.sales.append((account, month, amount))
        self.cache.pop((account, month), None)  # this report just went out of date

    def monthly(self, account, month):
        key = (account, month)  # everything that changes the answer belongs in the key
        if key not in self.cache:
            self.cache[key] = self._build(account, month)
        return list(self.cache[key])  # a copy, so a caller cannot edit the cached report

    def _build(self, account, month):
        self.builds += 1
        return [amount for a, m, amount in self.sales if a == account and m == month]
