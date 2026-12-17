places = ['germany', 'usa', 'france', 'protugal', 'dubai']
print(f"Original Order List \n {places}")
print(f"After sorting list \n {sorted(places)}")
print(f"Original Order List \n {places}")

places.reverse()
print(f"Reversing the order of list \n {places}")

places.reverse()
print(f"Back to the original order \n {places}")

places.sort()
print(f"Permanently sorting list \n {places}")

places.sort(reverse=True)
print(f"In desending order \n {places}")
