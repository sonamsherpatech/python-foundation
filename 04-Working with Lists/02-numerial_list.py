for value in range(1, 5):
    print(value)

numbers = list(range(1, 11))
print(numbers)

squares = []
for value in range(1, 11):
    squares.append(value ** 2)

print(squares)

print(f"Minimum value: {min(numbers)}")
print(f"Maximum value: {max(numbers)}")
print(f"Sum of List: {sum(numbers)}")

# List Comprehensions
squares = [value ** 2 for value in range(1, 11)]
print(squares)