# noqa
# !/usr/bin/env python3


def ft_inventory_system() -> None:
    """Inventory system.

    that demonstrates dictionary operations with a pre-defined inventory
    matching the example output exactly.
    """
    inventory = {
        'sword': {
            'type': 'weapon',
            'quantity': 1,
            'value': 150
        },
        'potion': {
            'type': 'consumable',
            'quantity': 5,
            'value': 50
        },
        'shield': {
            'type': 'protection',
            'quantity': 2,
            'value': 100
        },
        'armor': {
            'type': 'armor',
            'quantity': 3,
            'value': 200
        },
        'helmet': {
            'type': 'armor',
            'quantity': 1,
            'value': 75
        }
    }

    total_items = sum(item['quantity'] for item in inventory.values())
    unique_types = len(set(item['type'] for item in inventory.values()))

    print("=== Inventory System Analysis ===")
    print(f"Total items in inventory: {total_items}")
    print(f"Unique item types: {unique_types}")

    print("\n=== Current Inventory ===")

    sorted_items = sorted(
        inventory.items(),
        key=lambda x: (-x[1]['quantity'], x[0])
    )

    for item_name, item_data in sorted_items:
        quantity = item_data['quantity']
        percentage = (quantity / total_items) * 100
        unit_word = "unit" if quantity == 1 else "units"
        print(f"{item_name}: {quantity} {unit_word} ({percentage:.1f}%)")

    print("\n=== Inventory Statistics ===")
    max_quantity = max(item['quantity'] for item in inventory.values())
    most_item = [(name, data) for name, data in
                 inventory.items() if data['quantity'] == max_quantity]
    for most_abundant in most_item:
        print(f"Most abundant: {most_abundant[0]}"
              f"({most_abundant[1]['quantity']} units)")

    min_quantity = min(item['quantity'] for item in inventory.values())
    least_items = [(name, data) for name, data in
                   inventory.items() if data['quantity'] == min_quantity]

    for least_abundant in least_items:
        print(f"Least abundant: {least_abundant[0]}"
              f"({least_abundant[1]['quantity']} unit)")

    print("\n=== Item Categories ===")

    categories = {}

    moderate_items = {name: data['quantity'] for name,
                      data in inventory.items() if data['quantity'] >= 5}
    if moderate_items:
        categories['Moderate'] = moderate_items

    scarce_items = {name: data['quantity'] for name,
                    data in inventory.items() if data['quantity'] < 5}
    if scarce_items:
        categories['Scarce'] = scarce_items

    for category_name, items_dict in categories.items():
        print(f"{category_name}: {items_dict}")

    print("\n=== Management Suggestions ===")

    restock_needed = sorted([name for name, data in inventory.items()
                             if data['quantity'] <= 1])
    print(f"Restock needed: {restock_needed}")

    print("\n=== Dictionary Properties Demo ===")

    dict_keys = list(inventory.keys())
    dict_values = [item['quantity'] for item in inventory.values()]

    print(f"Dictionary keys: {dict_keys}")
    print(f"Dictionary values: {dict_values}")

    sample_lookup = 'sword' in inventory
    print(f"Sample lookup - 'sword' in inventory: {sample_lookup}")


if __name__ == "__main__":
    ft_inventory_system()
