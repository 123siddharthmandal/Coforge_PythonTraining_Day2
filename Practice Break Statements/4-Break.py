for num in range(1, 501):

    # Skip numbers divisible by 6
    if num % 6 == 0:
        continue

    # Stop when first number divisible by 41 is found
    if num % 41 == 0:
        print("First number divisible by 41 found:", num)
        break

    # Print only odd numbers
    if num % 2 != 0:
        print(num)