from cs50 import get_float

# Declare variables
change = 0
count = 0

#  prompt user for positive input
while change <= 0:
    change = get_float("Change owed: ")
    cents = round(change * 100)

# count 25c
while cents > 0:
    if cents >= 25:
        cents = cents - 25
        count = count + 1
# count 10c
    elif cents >= 10:
        cents = cents - 10
        count = count + 1
# count 5c
    elif cents >= 5:
        cents = cents - 5
        count = count + 1
# count 1c
    elif cents >= 1:
        cents = cents - 1
        count = count + 1

print(count)
