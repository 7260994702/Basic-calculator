menu={
    "milk_tea": 50,
    "black_tea": 40,
    "green_tea": 45,
    "white_tea": 35,
    "cheese_tea": 60,
    "fruit_tea": 55
}

print("Welcome to our cafe!")
print("""
milk_tea: RS50
black_tea: RS40
green_tea: RS45
white_tea: RS35
cheese_tea: RS60
fruit_tea: RS55
""")

order_total = 0

item_1 = input("Please enter the first item you would like to order: ")

if item_1 in menu:
    order_total += menu[item_1]
    print(f"{item_1} added to your order.")
else:
    print("Sorry, we don't have that item.")

another_item = input("Would you like to order another item? (yes/no): ")

if another_item == "yes":
    item_2 = input("Please enter the second item you would like to order: ")
    if item_2 in menu:
        order_total += menu[item_2]
        print(f"{item_2} added to your order.")
    else:
        print("Sorry, we don't have that item.")

print(f"Your total order amount is: RS{order_total}")
