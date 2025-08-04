#print(type("Hello"))
#print(type(123))
#print(type(12.3))
#print(type(True))

#name = input("Enter you name")
#name_l = len(name)
#print("Number of letters in your name: " + str(name_l))

print("Welcome to the tip calculator!")
bill = float(input("What was the total bill?"))
tip = int(input("how much tip would you like to give? 10, 12, or 15?"))
people = int(input("How many people to split the bill?"))
total = tip/100 * bill + bill
split = total/people
split = round(split, 2)
print(f"Each person should pay:{split}")