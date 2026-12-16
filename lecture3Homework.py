#Task1

first_name = input("Enter your first mame: ")
last_name = input("Enter your last name: ")

first_name = first_name.strip().title()
last_name = last_name.strip().title()

print(first_name, last_name)

#Task2

text = "My favorite thing is Python"
text = text.replace("thing", "language")
print(text)

print(text.find("Python"))
print(text[12:])

#Task3

name = input("Enter your name: ")
work_space = input("Enter your work space: ")

name = name.title()
work_space = work_space.title()

print(f"Hello " + name + " your work space is " + work_space)

