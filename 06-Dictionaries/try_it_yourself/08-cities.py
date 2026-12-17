cities = {
    'new york': {
        'country' : 'usa',
        'population' : 20_00_000,
        'fact' : 'New York public library houses over 50 million books.',
    },
    'paris': {
        'country' : 'france',
        'population' : 20_50_000,
        'fact' : 'The Louvre Museum in Paris is the world largest art museum.',
    },
    'tokyo': {
        'country' : 'japan',
        'population': 14_25_000,
        'fact' : 'Tokyo experiences around 1,500 minor earthquakes per year.',
    }
}

for city, city_info in cities.items():
    print(f"\n{city.title()}")

    print(f"\tThe {city.title()} is in {city_info['country'].title()}.\n\t"
          f"It has population of {city_info['population']}\n\t"
          f"One of the interesting fact about {city.title()} is\n\t"
          f"{city_info['fact']}")