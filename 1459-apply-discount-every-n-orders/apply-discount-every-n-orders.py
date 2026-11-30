class Cashier:

    def __init__(self, n: int, discount: int, products: list[int], prices: list[int]):
        self.n = n
        self.discount = discount
        self.customer_count = 0
        self.price_map = dict(zip(products, prices))

    def getBill(self, product: list[int], amount: list[int]) -> float:
        self.customer_count += 1
        subtotal = 0

        for prod_id, qty in zip(product, amount):
            subtotal += qty * self.price_map[prod_id]

        if self.customer_count % self.n == 0:
            return subtotal * (100 - self.discount) / 100.0
        return float(subtotal)

# Your Cashier object will be instantiated and called as such:
# obj = Cashier(n, discount, products, prices)
# param_1 = obj.getBill(product,amount)