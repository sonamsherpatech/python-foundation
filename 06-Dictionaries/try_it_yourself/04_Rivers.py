Rivers = {
    'nile' : 'egypt',
    'koshi' : 'nepal',
    'ganga' : 'india',
}

for river, country in Rivers.items():
    print(f"The {river.title()} river runs through {country.title()}")

print("The rivers included in the dictionary are:")
for river in Rivers.keys():
    print(river.title())

print("The Country included in the dictionary are:")
for country in Rivers.values():
    print(country.title())