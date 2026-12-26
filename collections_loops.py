orders = [
    {
        "part": "bolt",
        "qty": 12,
        "status": "open"
    },
    {
        "part": "nut",
        "qty": 18,
        "status": "open"
    },
    {
        "part": "wing",
        "qty": 3,
        "status": "closed"
    }
]

sum = 0

for order in orders:
    if order["status"] == "open":
        sum += order["qty"]

print(f"{sum}")
