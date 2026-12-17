person_0 = {
    'first_name' : 'Milan',
    'last_name' : 'Khanal',
    'age' : 22,
    'city' : 'Kathmandu',
}

person_1 = {
    'first_name' : 'Rohan',
    'last_name' : 'Khanal', 
    'age' : 23,
    'city' : 'Kathmandu'
}

persons = [person_0, person_1]

for person in persons:
    print(f"\nName: {person['first_name']} {person['last_name']}")
    print(f"Age: {person['age']}")
    print(f"City: {person['city']}")