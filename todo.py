# Todo list as a list.
todo = [
    "Eat pie",
    "Drink water",
    "Make Salsa",
    "Make lemonade"
]

# For each item in list, it formats it into this form.
for i, task in enumerate(todo):
    print(f"{int(i) + 1}. {task}")