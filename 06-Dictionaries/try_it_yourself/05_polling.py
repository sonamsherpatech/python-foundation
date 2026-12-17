favorite_languages = {
    'jen' : 'python',
    'sarah': 'c',
    'edward': 'rust',
    'phil' : 'python',
}

peoples = ['phil', 'milan', 'edward', 'rohan', 'ujjwal']

for people in peoples:
    if people in favorite_languages.keys():
        print(f"Hey {people.title()}, Thanks for participating in our poll.")
    else:
        print(f"Hey {people.title()}, We really request you to take the poll. Thank you!")
# for name in favorite_languages.keys():
#     if name in peoples:
#         print(f"Hey {name.title()}, Thanks for participating in our poll.")
#     else:
#         print(f"Hey {name.title()}, We really request you to take the poll. Thank you!")