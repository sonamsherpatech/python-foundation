favorite_languages = {
    'jen' : 'python',
    'sarah': 'c',
    'edward': 'rust',
    'phil' : 'python',
}
friends = ['phil', 'sarah']

# language = favorite_languages['sarah'].title()
# print(f"Sarah's favorite language is {language}")
# # print(favorite_languages['sonam'])
# language = favorite_languages.get('sonam', 'No favorite language exist for Sonam in our database.')
# print(language)

# for name, fav_lang in favorite_languages.items():
#     print(f"\nName: {name}")
#     print(f"Favorite Langauge: {fav_lang}")

# for name in favorite_languages.keys():
#     print(name.title())

# for name in favorite_languages.keys():
#     print(f"Hi {name.title()}")

#     if name in friends:
#         language = favorite_languages[name].title()
#         print(f"\t{name.title()}, I see you love {language}!")

# if 'eren' not in favorite_languages.keys():
#     print("Eren, please take our poll!")

# for name in sorted(favorite_languages.keys()):
#     print(f"{name.title()}, thank you for taking the poll!")

for language in set(favorite_languages.values()):
    print(language.title())