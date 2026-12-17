# Slices
players = ['kane', 'musiala', 'kimmich', 'neuer', 'dier']

print("The first three players of Bayern Munich are:")
for player in players[:3]:
    print(player)

print("The three players form midddle of the list are: ")
for player in players[1:4]:
    print(player)

print("The last three players from the list are:")
for player in players[2:]:
    print(player)

# Pizza
my_pizzas = ['pepporoni', 'cheese', 'chicken']
friend_pizzas = my_pizzas[:]

my_pizzas.append('veg')
friend_pizzas.append('buff')

print("My favorite pizzas are: ")
for pizza in my_pizzas:
    print(pizza)

print("\nMy friend favorite pizzas are: ")
for pizza in friend_pizzas:
    print(pizza)

# More Loops
