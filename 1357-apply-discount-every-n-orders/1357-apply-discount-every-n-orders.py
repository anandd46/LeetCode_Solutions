class Cashier(object):

    def __init__(self, n, discount, products, prices):
        self.n = n
        self.discount = (100 - discount) / 100.0
        self.prices = dict(zip(products, prices))
        self.count = 0

    def getBill(self, product, amount):
        self.count += 1
        total = 0.0
        for p, a in zip(product, amount):
            total += self.prices[p] * a
        if self.count % self.n == 0:
            total *= self.discount
        return total