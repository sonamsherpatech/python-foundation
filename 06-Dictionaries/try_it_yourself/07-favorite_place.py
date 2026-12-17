favorite_places = {
    'milan' : ['usa', 'uk', 'france'],
    'rohan': ['germany', 'france'],
    'ujjwal': ['indonesia'],
}

short_forms = ['usa', 'uk']

for name, places in favorite_places.items():
    print(f"\n{name.title()}'s favorite places are: ")

    for place in places:
        if place in short_forms:
            print(f"\t{place.upper()}")
        else:
            print(f"\t{place.title()}")
