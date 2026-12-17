guests = ['michael jackson', 'cristiano ronaldo', 'john chamling rai']
print(f"Hey {guests[0].title()}, I would like to invite you to the dinner.")
print(f"Hey {guests[1].title()}, I would like to invite you to the dinner.")
print(f"Hey {guests[2].title()}, I would like to invite you to the dinner.")
print(f"I am inviting {len(guests)} peoples.")


print(f"{guests[2].title()} can't make up to the dinner.")
guests[2] = 'balen shah'
print(f"Hey {guests[0].title()}, I would like to invite you to the dinner.")
print(f"Hey {guests[1].title()}, I would like to invite you to the dinner.")
print(f"Hey {guests[2].title()}, I would like to invite you to the dinner.")
print(f"I am inviting {len(guests)} peoples.")

print("Hey everyone, I have found even bigger table, so I will be inviting more people to the dinner.")

guests.insert(0, 'sudan gurung')
guests.insert(2, 'samay raina')
guests.append('kylian mabappe')
print(f"Hey {guests[0].title()}, I would like to invite you to the dinner.")
print(f"Hey {guests[1].title()}, I would like to invite you to the dinner.")
print(f"Hey {guests[2].title()}, I would like to invite you to the dinner.")
print(f"Hey {guests[3].title()}, I would like to invite you to the dinner.")
print(f"Hey {guests[4].title()}, I would like to invite you to the dinner.")
print(f"Hey {guests[5].title()}, I would like to invite you to the dinner.")
print(f"I am inviting {len(guests)} peoples.")

print("Hey everyone, the new dinner table won't be available. I would be inviting only two people.\nSorry for inconvience.")

print(f"Sorry {guests.pop().title()}, You are not invited to dinner.")
print(f"Sorry {guests.pop().title()}, You are not invited to dinner.")
print(f"Sorry {guests.pop().title()}, You are not invited to dinner.")
print(f"Sorry {guests.pop().title()}, You are not invited to dinner.")

print(f"Hey {guests[0].title()}, You are still invited to the dinner.")
print(f"Hey {guests[1].title()}, You are still invited to the dinner.")
print(f"I am inviting {len(guests)} peoples.")

print(guests)
del guests[0]
del guests[0]

print(guests)