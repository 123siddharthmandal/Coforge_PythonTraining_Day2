sentence = input("Enter a sentence: ")

vowels = 0
consonants = 0

for ch in sentence:

    # Skip spaces
    if ch == " ":
        continue

    # Stop if ! is encountered
    if ch == "!":
        break

    # Check only alphabet characters
    if ch.isalpha():

        # Check for vowels
        if ch.lower() in "aeiou":
            vowels = vowels + 1

        # Otherwise consonants
        else:
            consonants = consonants + 1

print("Total Vowels =", vowels)
print("Total Consonants =", consonants)