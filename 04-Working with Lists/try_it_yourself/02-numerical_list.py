# Counting to twenty
for num in range(1, 21):
    print(num)

# One Million
# for num in range(1, 1_000_000):
#     print(num)

number_to_million = list(range(1, 1_000_001))
print(f"Minimum value {min(number_to_million)}")
print(f"Minimum value {max(number_to_million)}")
print(f"Sum to one million {sum(number_to_million)}")

# Odd Numbers
odd_nums = list(range(1, 20, 2))
for odd_num in odd_nums:
    print(odd_num)

# Multiple of Threes
mul_of_threes = list(range(3, 31, 3))
for mul_of_three in mul_of_threes:
    print(mul_of_three)

# Cubes
cubes = []
for num in range(1, 11):
    cubes.append(num ** 3)

for cube in cubes:
    print(cube)

# Cubes using list comprehension
cubes = [num ** 3 for num in range(1, 11)]
print(cubes)