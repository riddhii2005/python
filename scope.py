# # # def display():
# # #     x = 20  # Local variable
# # #     print(x)

# # # display()

# # # x = 10  # Global variable

# # # def display():
# # #     print(x)

# # # display()

# # count = 0
# # def add():
# #     global count  # Declare count as a global variable
# #     count = count + 1  # Increment the global variable


# # add()
# # add()
# # print(count)  # Output: 2


# # NESTED FUNCTION
# # def outer():
# #     msg = "Hi from outer"

# #     def inner():
# #         print(msg)

# #     inner()

# # outer()

# #LEGB IN ACTION
# x = "global"
# def outer():
#     x = "enclosing"
#     def inner():
#         x = "local"
#         print(x)
#     inner()
#     print(x)

# outer()
# print(x)  # Error
# print(len("python"))