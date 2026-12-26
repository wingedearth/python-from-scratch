part_name = "Bolt"
quantity = 18
unit_cost = 1.25
is_rush = True
status = "Standard"

total_cost = quantity * unit_cost

if is_rush == True:
    status = "Expedite"
elif quantity >= 10:
    status = "Bulk"

print(f"{part_name}, ${total_cost:.2f}, {status}")
