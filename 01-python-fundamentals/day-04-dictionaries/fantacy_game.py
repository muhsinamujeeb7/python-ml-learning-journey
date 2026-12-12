stuff = {
    'rope': 1,
    'torch': 6,
    'gold coin': 42,
    'dagger': 1,
    'arrow': 12
}


def display_inventory(inventory):
    print("Inventory:")

    item_total = 0

    for item, quantity in inventory.items():
        print(quantity, item)
        item_total += quantity

    print("Total number of items:", item_total)


display_inventory(stuff)
