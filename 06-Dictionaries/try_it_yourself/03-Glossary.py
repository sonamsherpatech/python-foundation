python_words = {
    'string' : "Sequence of characters.",
    'interpreter' : 'Turns Python code into machine level code one line at a time',
    'variables' : 'A contanier to store values',
    'lists': 'A storage for collection of related values',
    'if' : 'A keyword in Python that helps take decisions.'
}

# print("Interpreter")
# print(f"\t{python_words['interpreter']}")
# print("\nString")
# print(f"\t{python_words['string']}")
# print("Lists")
# print(f"\t{python_words['lists']}")
# print("Variables")
# print(f"\t{python_words['variables']}")
# print("If")
# print(f"\t{python_words['if']}")

for word, meaning in python_words.items():
    print(f"\n{word}")
    print(f"\t{meaning}")
