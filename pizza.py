print("Welcome to python Pizza Deliveries")
amount = 0
size = input("What is the pizza you want? S M or L: ")
if size == "S":
    amount = 15
elif size == "M":
    amount = 20
elif size == "L":
    amount = 25
else:
    print("Give the correct input values")
pepperoni = input("Do you want pepperoni? Y or N: ")
if pepperoni == "Y" and size == "S":
    amount += 2
elif pepperoni == "Y" and size == "M" or size == "L":
    amount += 3
extra_cheese = input("Do you want extra cheese? Y or N: ")
if extra_cheese == "Y":
    amount +=1

print(f"Your final Bill amount is ${amount}")