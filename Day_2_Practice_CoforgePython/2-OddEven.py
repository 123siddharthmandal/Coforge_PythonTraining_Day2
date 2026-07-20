odd_numbers = []
even_numbers = []

odd_count = 0
even_count = 0

odd_sum = 0
even_sum = 0

for i in range(1, 21):
    if i == 11:
        print("Loop stopped at:", i)
        break

    if i % 2 == 0:
        even_numbers.append(i)
        even_count += 1
        even_sum += i
    else:
        odd_numbers.append(i)
        odd_count += 1
        odd_sum += i

total_sum = odd_sum + even_sum
odd_average = odd_sum / odd_count if odd_count else 0
even_average = even_sum / even_count if even_count else 0

print("Odd numbers:", odd_numbers)
print("Even numbers:", even_numbers)
print("Count of odd numbers:", odd_count)
print("Count of even numbers:", even_count)
print("Sum of odd numbers:", odd_sum)
print("Sum of even numbers:", even_sum)
print("Average of odd numbers:", odd_average)
print("Average of even numbers:", even_average)
print("Total sum of odd and even numbers:", total_sum)
print("Total average of odd numbers:", odd_average)
print("Total average of even numbers:", even_average)

