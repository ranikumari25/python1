Prices = {
    "Apple": 50,
    "Banana": 30,
    "Milk": 60,
    "Bread": 40,
    "Rice": 80
}

out_of_stock = "Milk", "Bread"

Order = [
    ["Apple", "Banana", "Milk"],
    ["Rice", "Bread"],
    ["Apple", "Rice"]
]

for order in Order:
    total = 0
    final_order = []

    for item in order:
        if item in out_of_stock:
            print(item, "is unavailable")
        else:
            total = total + Prices[item]
            final_order.append(item)

    print("Final Order:", final_order)
    print("Total Price:", total)