
#UNBOUNDLOCALERROR
# # # n = 1
# # # def f():
# # #     global n
# # #     n += 1
# # # f()
# # # print(n)


#NAMEERROR
# # def f(): 
# #     global y
# #     y = 5
# # f()
# # print(y)  # Error: y is not defined outside the function    
# def outer():
#     z = 10


#SYNTAX ERROR(NONLOCAL)
#     def inner():
#         nonlocal z
#         z = 20
#         print("Inner:", z)

#     inner()
#     print("Outer:", z)

# outer()


#SYNTAX ERROR(LOCAL)
# def f():
#     global a
#     print(a)

# a = 10
# f()
    