pizza_topping = "Pepporoni"
print("Is pizza topping == 'pepporoni'? I predict True.")
print(pizza_topping.lower() == 'pepporoni')

print("\nIs pizza topping == 'cheese'? I predict False.")
print(pizza_topping.lower() == 'cheese')

print("\nIs pizza topping == 'chicken'? I predict False.")
print(pizza_topping.lower() == 'chicken')

friend_fav = pizza_topping.lower()
print("\nIs my friend favorite pizza pepporoni pizza? I predict True.")
print(friend_fav == 'pepporoni')

age = 18
print("If age is equals 18? You can start dating.", age == 18)
print("If age is not equals to 19. You are not Ninteen.", age != 19)
print("If age is greater than 19, You are adult", age > 18)
print("If age is less than 60, You cannot retire.", age < 60)
print("If age is greater than or equal to 18, you can vote", age >= 18)
print("If age is less than or equal to 15, you cannot have driving license.", age <= 15)

pizza_toppings = ['cheese', 'chicken']
toppings = 'buff'
print('Is buff pizza in todays menu??', toppings in pizza_toppings)
toppings = 'pepporoni'
print('Is pepporoni pizza not in todays menu??', toppings not in pizza_toppings)