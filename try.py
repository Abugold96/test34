# # number = 100
# # while number > 0:
# #     print(number)
# #     number //= 2

# # command = ""
# # while command.lower() != "quit" and command != "QUIT":
# #     command = input(">")
# #     print("ECHO", command)

# #     # Infinite Loops

# # while True:
# #     command = input(">")
# #     print("ECHO", command)
# #     if command.lower() == "quit":
# #         break
# count = 0
# for number in range(1, 10):
#     if number % 2 == 0:
#         count += 1
#         print(number)
# print(f"We have {count} even numbers")

# # Functions


# def greet(first_name, last_name):
#     print(f"Hi {first_name} {last_name}")
#     print("Welcome aboard")


# greet("Abubakar", "Bello")
# greet("Lanre", "Bello")

# def greet(name):
#     print(f"Hi {name}")

# # types of functions
# # perform a task
# # return a value
# def get_greeting(name):
#     return f"Hi {name}"

# # message = get_greeting("Abubakar")

# def increment(number, by=1):
#     return number + by


# print(increment(2, 5))


def multiply(*numbers):
    total = 1
    for number in numbers:
        total *= number
    return total


print(multiply(2, 3, 4, 5, 6))
