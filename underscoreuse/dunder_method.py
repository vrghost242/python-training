class Cart:
    def __init__(self, items):
        self.items = items
    def __len__(self):
        return len(self.items)
    def __str__(self):
        return f"Cart with {len(self)} items"
    def __repr__(self):
        return f"Cart({self.items!r})"
    def __add__(self, other):
        return Cart(self.items + other.items)
    def get_cart(self):
        return self.items

cart = Cart(["apple", "banana"])
print(cart)
print(len(cart))
print(str(cart))
print(
    cart.get_cart()
)
