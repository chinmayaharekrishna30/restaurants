menu = {
    'pizza' :100,
    'burgger' :120,
    'pasta' :90,
    'cold coffee' :80,
    'coffee' :70,
    'tea' :20,
}
print(menu)
print("welcome to roshan resturant")
print("pizza: RS100\nburgger: RS120\npasta:RS90\ncold coffee: RS80\ncoffee: RS70\ntea: RS20")
order_total =0
item_1 = input("enter which item you want to order = ")
if item_1 in menu:
    order_total += menu [item_1]
    print("your item {item_1} has been added yo your order")
else:
    print("order item {item_1} is not avaialable yet")
another_order =input("do you want another item ? (yes/no) ")
if another_order =='yes':
        item_2 = input ("enter the name of second item = ")
        if item_2 in menu:
            order_total+= menu[item_2]
            print("item {item_2} has been added to your order ")
        else:
            print("order item{item_2} is not abaialable")
print("the total amount of the item to pay is {order_total}")      
