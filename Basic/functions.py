#Functions simple

# def function1():
#     print('Ram Ram')

# function1() #Function call


#Function 2

# def function2(a, b):
#     return (a+b)/2
# c = 5
# d = 5

# total = function2(c,d)
# print(total)

#Function 3

# def avg():
#     a = int(input("Enter you number: "))
#     b = int(input("Enter you number: "))
#     c = int(input("Enter you number: "))
#     d = int(input("Enter you number: "))
#     total = (a+b+c+d)/4
#     return total

# print(avg()) 

#Function 4

# def greet(name):
#     gr = "Hello " + name
#     return gr

# a = input("Input name: ")
# print(greet(a))


# Default value Parimater

# def greet(name = "Ram Ram"):
#     gr = "Hello " + name
#     return gr

# print(greet())
# print(greet("Rishabh "))


# Using only one argument as default Parameter

# def function2(a, b = 8):  #  NOTE: Like C++, Python requires default parameters to come AFTER non-default parameters (right-to-left).
#     return (a+b)/2
# c = 7
# d = 5

# total = function2(c)
# print(total)

# Using default parameter for first argument and non-default parameter for second argument 

# def function2(a = None , b = 0):  
#     if a is None:
#         a = 8
#     return (a+b)/2
# c = 5
# d = 7
# # Explicitly pass b=d while skipping 'a'
# total = function2(b = d)
# print(total)


# Rcursive function

# def factorial(a):

#     if a == 1 or a == 0:
#         return 1
#     ans = a * factorial(a-1)
#     return ans

# c = 6
# b = factorial(c)
# print(b)    


# Problem 1

# def greater_number(a, b,c):
#     if(a >= b and a >= c): return a
#     elif(b >= a and b >= c): return b
#     else : return c
# a = 5
# b = 5000
# c = 54562
# d = greater_number(a,b,c)
# print(f"{d} is the greatest number")



# Problem 3


a = 5
b = 7
print(a, end = '')
print(b)


# Problem 4 Sum of n natural number

# def sumof_n_number(a):
#     if (a == 1):
#         return 1
#     answer = a + sumof_n_number(a-1)
#     return answer

# n = 10
# print(sumof_n_number(n))

# Problem 5
# * * * *    for  example: n = 4
# * * *
# * * 
# *

# def print_pattern(n):
#     if(n == 0): return 
#     for i in range(n, 0, -1):
#         print(" * " * i)

# print_pattern(0)


# # Problem 5.1 
# #*        for n = 3
# #*  * 
# #*  *  * 

# def print_pattern(n):
#.    if(n == 0): return 
#     for i in range(0, n+1):
#         print(" * " * i)

# print_pattern(3)


# Problem 7 

# a = ["Rishabh Ghuwalewala", "Laxmi Ghuwalewala", "Krishna Ghuwalewala"]

# def rem(l, word):
#     n = []
#     for i in l:
#         if not(i == word):
#             n.append(i.strip(word))
#     return n

# print(rem(a, "wala"))

