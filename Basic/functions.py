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

def factorial(a):

    if a == 1 or a == 0:
        return 1
    ans = a * factorial(a-1)
    return ans

c = 6
b = factorial(c)
print(b)    