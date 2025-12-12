print("welcome to the item counter!")
print("=" * 30)


total_money = int(input("entre total money you have: "))
item_price = int(input("enter price of one item: "))


items_can_buy = total_money / item_price

print("total items can buy:", items_can_buy,"numbers")