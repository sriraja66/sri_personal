# 1. E-commerce Cart Simulation
# You’re managing a shopping cart using a dictionary:
cart = {
    "Laptop": 55000,
    "Mouse": 800,
    "Keyboard": 1200
}
# Write a function that:
# Adds new items to the cart or updates existing ones.
# Removes an item if requested.
# Prints the total cost after all updates.
def carts (request:str,item:str,price:int):
    request = request.split() and request.lower()
    if request == "delete":
        if item in carts:
            carts.pop(item)
        else:
            return("the item is not found")

    if item in carts.keys():
        carts[item]=price
    else:
        carts[item]=price
    sum=0
    for k,v in carts:
        sum= sum+v
    print(sum) 

carts("update","pen",20)