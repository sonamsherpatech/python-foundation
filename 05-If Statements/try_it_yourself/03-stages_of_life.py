age = -1

if age >= 65:
    stage = 'elder'
elif age >= 20:
    stage = 'adult'
elif age >= 13:
    stage = 'teenager'
elif age >= 4:
    stage = 'kid'
elif age >= 2:
    stage = 'toddler'
else:
    stage = 'baby'

print(f"The person with age = {age} is {stage}")