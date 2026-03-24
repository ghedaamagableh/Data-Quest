import sys

inventory = {}

for arg in sys.argv[1:]:
    item, qty = arg.split(":")
    inventory[item] = int(qty)

total_items = sum(inventory.values())
unique_items = len(inventory)

sorted_items = sorted(inventory.items(), key=lambda x: x[1], reverse=True)

most_item = max(inventory.items(), key=lambda x: x[1])
least_item = min(inventory.items(), key=lambda x: x[1])

categories = {
    "Moderate": {},
    "Scarce": {}
}

for item, qty in inventory.items():
    if qty >= 5:
        categories["Moderate"][item] = qty
    else:
        categories["Scarce"][item] = qty

restock = []
for item, qty in inventory.items():
    if qty <= 1:
        restock.append(item)

print("=== Inventory System Analysis ===")
print(f"Total items in inventory: {total_items}")
print(f"Unique item types: {unique_items}")

print("=== Current Inventory ===")
for item, qty in sorted_items:
    percent = (qty / total_items) * 100
    print(f"{item}: {qty} units ({percent:.1f}%)")

print("=== Inventory Statistics ===")
print(f"Most abundant: {most_item[0]} ({most_item[1]} units)")
print(f"Least abundant: {least_item[0]} ({least_item[1]} units)")

print("=== Item Categories ===")
print(f"Moderate: {categories['Moderate']}")
print(f"Scarce: {categories['Scarce']}")

print("=== Management Suggestions ===")
print(f"• Restock needed: {restock}")

print("=== Dictionary Properties Demo ===")
print(f"Dictionary keys: {list(inventory.keys())}")
print(f"Dictionary values: {list(inventory.values())}")
print(f"Sample lookup - 'sword' in inventory: {'sword' in inventory}")