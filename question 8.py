import random

# Generate list of 10 random integers between 1 and 100
random_numbers = [random.randint(1, 100) for _ in range(10)]

# Calculate average
average = sum(random_numbers) / len(random_numbers)

print("Random numbers:", random_numbers)
print("Average:", average)