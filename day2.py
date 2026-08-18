# #Problem 1
# colors = ["red", "green", "blue"]
# for i, color in enumerate(colors):
#     print(f"{i}: {color}")


# #Problem 2
# students = ["Ann", "Ben", "Ced"]
# grades = [90, 85, 78]

# for student, grade in zip(students, grades):
#     print(f"{student} scored {grade}")


# #Problem 3
# words = ["hi", "world", "python"]
# mapping = {i: word for i,word in enumerate(words)}
# print(mapping)

# #Tuple unpacking
# coords = (10,20)

# x, y = coords
# print(x)
# print(y)

# #problem 2
# first = "hot"
# second = "cold"

# first, second = second, first
# print(first)
# print(second)

# results = [("Ann", 90), ("Ben", 85), ("Ced", 78)]

# for name, score in results:
#     print(f"{name}: {score}")


#Type Hinting

def is_adult(age: int) -> bool:
    return age >= 18

def full_name(first: str, last: str) -> str:
    return first + " " + last

def average(temps: list[float]) -> float:
    return sum(temps)/ len(temps)


#Error Handling

def save_divide(a, b):
    try:
        return a / b
    except ZeroDivisionError:
        return "Error: division by zero"


print(save_divide(10,0))

def to_number(text):
    try:
        return int(text)
    except ValueError:
        return "Not a valid Error"

def get_user(users, name):
    try:
        return users[name]
    except KeyError:
        return "User not found"
