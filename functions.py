def greet(name: str, greeting: str = "Hello", excited: bool = False) -> str:
    punc = "!" if excited else "."
    return f"{greeting}, {name}{punc}"

def total_qty(orders: list[dict[str, str | int]], status: str | None = None) -> int:
    total = 0
    for order in orders:
        if status is None or order.get("status") == status:
            total += int(order["qty"])
    return total

if __name__ == "__main__":
    order1 = { "name": "X", "qty": 3, "status": "open" }
    order2 = { "name": "Y", "qty": 5, "status": "open" }
    order3 = { "name": "Z", "qty": 7, "status": "closed" }
    order4 = { "name": "Q", "qty": 15 }
    print(greet(name="Andrew", excited=True))
    print(greet(name="Pandrew"))
    print(greet(name="Partner", greeting="Howdy", excited=True))
    print(total_qty(orders = [order1, order2, order3], status = "open"))
