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

open_parts = [order["part"] for order in orders if order["status"] == "open"]
total = 0

for order in orders:
    if order["status"] == "open":
        total += order["qty"]

print(f"{total}")
print(f"{open_parts}")
