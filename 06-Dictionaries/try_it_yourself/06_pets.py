pet_1 = {
    'kind': 'dog',
    'owner' : 'milan',
}

pet_2 = {
    'kind': 'cat',
    'owner' : 'sonam',
}

pet_3 = {
    'kind': 'horse',
    'owner' : 'rohan',
}

pets = [pet_1, pet_2, pet_3]

for pet in pets:
    print(f"This {pet['kind']} belongs to {pet['owner'].title()}")