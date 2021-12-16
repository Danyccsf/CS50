from cs50 import get_float

# Prompt user for an amount of change.
dollars = get_float("Change owed: ")

# While dollars are less than 0, prompt user for an amount of change.
while (dollars <= 0):
    dollars = get_float("Change owed: ")

# Otherwise, convert the dolars to Cents and round cents to nearest penny
else:
    cents = round(dollars * 100)

    q = 25
    d = 10
    n = 5
    p = 1

    coins = 0

    # While we can use quarters, add a quarter
    while (cents >= q):
        # how much change would be left over
        cents = cents - q
        # how many coins do you need in order to make change
        coins += 1

    # while we can use dimes, add a dime.
    while (cents >= d):
        cents = cents - d
        coins += 1

    # while we can use nickel, add a nickel.
    while (cents >= n):
        cents = cents - n
        coins += 1

    # while we can use penny, add a penny.
    while (cents >= p):
        cents = cents - p
        coins += 1

    # Print the minimun number of coins
    print(f"Coins: {coins}")