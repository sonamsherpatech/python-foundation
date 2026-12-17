available_toppings = ['mushrooms', 'olives', 'pepperoni', 'pineapple', 'extra cheese', 'green peppers']
requested_toppings = ['mushrooms', 'french fries', 'green peppers']
# requested_toppings = []

# if 'mushrooms' in requested_toppings:
#     print("Adding Mushrooms.")
    
# if 'pepporoni' in requested_toppings:
#     print("Adding Pepporoni.")
    
# if 'extra cheese' in requested_toppings:
#     print("Adding extra cheese.")

# print("\n Finished making your pizza!")

# if requested_toppings:
#     for requested_topping in requested_toppings:
#         if requested_topping == 'green peppers':
#             print("Sorry, we are out of green peppers right now.")
#         else:
#             print(f"Adding {requested_topping}")
# else:
#     print("Are you sure you want a plain pizza?")

# print("\nFinished making your pizza.")
for requested_topping in requested_toppings:
    if requested_topping in available_toppings:
        print(f"Adding {requested_topping}")
    else:
        print(f"Sorry, we don't have {requested_topping}.")

print("\nFinished making your pizza.")