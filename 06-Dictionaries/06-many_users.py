users = {
    'sonam' : {
        'first_name': 'sonam',
        'last_name': 'sherpa',
        'location' : 'budhanilkantha',
    },
    'rohan' : {
        'first_name': 'rohan',
        'last_name': 'shrestha',
        'location' : 'kalanki',
    },
    'milan' : {
        'first_name': 'milan',
        'last_name': 'khanal',
    },
}

for username, user_info in users.items():
    print(f"\nUsername: {username}")
    full_name = f"{user_info['first_name']} {user_info['last_name']}"
    location = user_info['location']

    print(f"\tFull Name: {full_name.title()}")
    print(f"\tLocation: {location.title()}")