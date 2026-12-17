favorite_numbers = {
    'milan' : [7, 77, 777],
    'ujjwol' : [6, 66, 666],
    'rohan' : [10, 11, 16],
    'nischal' : [22, 25, 34],
    'sunil' : [1],
}

for name, numbers in favorite_numbers.items():
    if len(numbers) > 1:
        print(f"\n{name.title()}'s favorite numbers are: ")
    else:
        print(f"\n{name.title()}'s favorite numbers is: ")

    for number in numbers:
        print(f"\t{number}")
# print(f"Milan favorite number is {favorite_numbers['milan']}")
# print(f"Ujjwol favorite number is {favorite_numbers['ujjwol']}")
# print(f"Rohan favorite number is {favorite_numbers['rohan']}")
# print(f"Nischal favorite number is {favorite_numbers['nischal']}")
# print(f"Sunil favorite number is {favorite_numbers['sunil']}")