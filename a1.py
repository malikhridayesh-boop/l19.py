items = ["pencil","eraser","notebook","sharpener","glue"]
stock_counts = [12,0,8,5,3]
inventory = {item: count for item,count in zip(items, stock_counts)}
print("Inventory:", inventory)
in_stock_items = [item for item in items if inventory[item] > 0]
print("Items in stock:", in_stock_items)
chosen_item = input("Enter the item you want to check: ")
if chosen_item not in inventory or inventory[chosen_item] == 0:
    print(f"Sorry, {chosen_item} is not available in stock.")
    exit()
prices = [10,5,40,15,20]
markup = int(input("enter the markup amount to add to every price:"))
marked_up_prices = list(map(lambda p: p + markup, prices))
print("Marked up prices:", marked_up_prices)
item_index = items.index(chosen_item)
chosen_price = marked_up_prices[item_index]
print(f"The price of {chosen_item} after markup is: {chosen_price}")
inventory[chosen_item] = inventory[chosen_item] - 1
print(f"Updated inventory after selling one {chosen_item}: {inventory}")
print("")
print("===== SCHOOL STORE INVENTORY MANAGEMENT SYSTEM =====")
print("item Bought: ", chosen_item)
print("Updated Inventory: ", inventory)
print("===============================")