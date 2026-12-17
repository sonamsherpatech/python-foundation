name = "yunil"
print(f"Hello {name.title()}, would you like to learn some Python today?")

name = "sonam sherpa"
print(name.title())
print(name.lower())
print(name.upper())

print('Albert Enistein once said, "A person who never made a mistake never tried anything new."')
famous_person = "Albert Enistein"
message = "A person who never made a mistake never tried anything new."
print(f'{famous_person} once said, "{message}"')

name = "\tIndrakala \nPokhrel\t"
print(name)
print(name.rstrip())
print(name.lstrip())
print(name.strip())

filename = 'python_notes.txt'
filename_without_extension = filename.removesuffix(".txt")
print(filename_without_extension)
