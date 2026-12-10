"""Single-process ledger exercise. No external database or game items."""
cash = {"A": 100, "B": 20}
cash["A"] += 30
stock = 1
orders = {}

def buy(buyer, request):
    global stock
    key = (buyer, request)
    if key in orders:
        return orders[key]
    if stock < 1 or cash[buyer] < 40:
        return None
    stock -= 1
    cash[buyer] -= 40
    cash["B"] += 38
    orders[key] = "pending"
    return orders[key]

first = buy("A", "001")
repeat = buy("A", "001")
late = buy("A", "002")
assert first == repeat == "pending" and late is None
assert cash == {"A": 90, "B": 58} and sum(cash.values()) + 2 == 150
assert stock == 0 and len(orders) == 1
profit = 5 * (9 * 2 - 10)
assert profit == 40
print("PASS", cash, "stock", stock, "pending", len(orders), "arbitrage", profit)
