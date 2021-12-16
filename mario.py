from cs50 import get_int

# Prompt user for height
n = get_int("Height: ")

# If height is less than 1 or greater than 8 (or not an integer) promt user again
while (n < 1 or n > 8):
    n = get_int("Height: ")

# Otherwise, iterate from 1 through height
else:
    for i in range(n):
        # Print out the spaces before hashtags
        for j in range(n - (i + 1)):
            print(" ", end="")

        # Print out the hashes
        for k in range(i + 1):
            print("#", end="")

        # Print out the new line
        print()