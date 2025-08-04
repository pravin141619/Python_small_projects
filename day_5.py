import random
letters = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j']
numbers = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9']
symbols = ['!', '#', '&', '*', '$']

p_letters = int(input("how many letters you like to have in your password? \n"))
p_numbers = int(input("how many numbers you like to have in your password? \n"))
p_symbols = int(input("how many symbols you like to have in your password? \n"))
password = ""
for i in range(1, p_letters + 1):
    rand = random.choice(letters)
    password += rand

for i in range(1, p_numbers + 1):
    rand = random.choice(numbers)
    password += rand
for i in range(1, p_symbols + 1):
    rand = random.choice(symbols)
    password += rand

print(password)
password = list(password)
print(password)

random.shuffle(password)
print(password)

password1 = ""
for j in password:
    password1 += j
print(password1)

