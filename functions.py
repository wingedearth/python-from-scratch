def greet(name: str, greeting: str = "Hello", excited: bool = False) -> str:
    punc = ""
    if excited == True:
        punc = "!"
    else:
        punc = "."
    return f"{greeting}, {name}{punc}"

def total_qty(orders: list[dict[str, str | int]], status: str | None = None) -> int:
    sum = 0
    for order in orders:
        sum += int(order["qty"])
    return sum

if __name__ == "__main__":
    order1 = { "name": "X", "qty": 3 }
    order2 = { "name": "Y", "qty": 5 }
    print(greet(name="Andrew", excited=True))
    print(greet(name="Pandrew"))
    print(greet(name="Partner", greeting="Howdy", excited=True))
    print(total_qty(orders = [order1, order2]))
