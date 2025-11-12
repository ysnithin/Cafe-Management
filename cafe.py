#PROJECT MINI PROJECT - CAFE MANAGEMENT
#step-1:  Gretting the user
#step-2:  Showing menu {'pizza':50,'salad':30,'burger':100,'pop corn':150}
#step-3:  note the item
#step-4:  Check the item in our menu
#           if Yes: add the cost
#               Ask user for anything else
#                   if Yes: note the second item
#                       Check the item in our menu
#                           calculate total cost & display
#                   if No: End order & display cost
#           if No: display error message
# 
#   

menu={'pizza':50,'salad':30,'burger':100,'pop corn':150,'chicken puff':100 }

print('Welcome to our Cafe')
print('pizza:50\nsalad:30\nburger:100\npop corn:150\nchicken puff:100')
order_item=input("enter your item: ")

order_total = 0
if order_item in menu:
    order_total += menu[order_item]
    order = input("Do you want anything else (yes/no): ")
    if order == "yes":
        order_item2 = input("Enter your second item: ")
        if order_item2 in menu:
            order_total += menu[order_item2]
            print(f'Your order value {order_total}')
    else:
        print(f'Your order value {order_total}')
else:
    print("You entered a wrong item")



