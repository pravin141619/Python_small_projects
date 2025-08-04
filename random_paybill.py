import random
friends = ["Alice", "Bob", "Charles", "David", "Emmy"]

# option 1
value = random.randint(0, 4)
print(friends[value])

# Option 2
print(random.choice(friends))

