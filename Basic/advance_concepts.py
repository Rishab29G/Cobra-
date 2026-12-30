# Walrus Operator    :=    (Allows you to assign values to variables as part of an expression.)
'''
if (n := len([1,2,3,4,5])) > 3:
    print(f"The list is too long ({n} elements, expected <= 3)")

print(n)
'''
# -------------------------------------------------------------------------------------------------------------------------

# Types Defination in Python.  
# Type hints are added using the colon (:) syntax for variables and the -> syntax for ftncion return types.

'''
n : int = 5

name : str = "Rishabh Ghuwalewala"

def sum(a : int, b : int) -> int:
    return a+b

print(sum(3,4))
'''


'''
from typing import List, Tuple, Dict, Union

#List of Integers
numbers: List[int] = [1,2,3,4,5]
print(numbers)

#Tuple of string and a integer
person: Tuple[str, int] = ('Alice', 30)
print(person)

#Dictonary with strings key and integers values
scores: Dict[str, int] = {"Rishabh" : 90, "Nikita" : 91, "Hetvi": 92} 
print(scores)

#Union type of variables that can hold strings and integers
a: Union[int, str] = "ID24QF6"
print(a)
'''

# -------------------------------------------------------------------------------------------------------------------------

# MATCH case       Is switch case for pytin language 
'''
def week(value):
    match value:
        case 1:
            return "Sunday"
        case 2:
            return "Monday"
        case 3:
            return "Tuesday"
        case 4:
            return "Wednesday"
        case 5:
            return "Thrusday"
        case 6:
            return "Friday"
        case 7:
            return "Saturday"
        case 8:
            return "Not valid input"
            
        case _:                        #Default case
            return "Unknown Status"

n = int(input("Enter the day: "))
print(week(n))
'''

# -------------------------------------------------------------------------------------------------------------------------

# Dictionary Merge

'''
dict1 = {'a':1, 'b':2}
dict2 = {'c':3, 'd':4}
dict3 = dict1 | dict2
print(dict3)
'''

# -------------------------------------------------------------------------------------------------------------------------

#Exception Handling in Python
'''
try:
    print(10/0)
except ZeroDivisionError as e:
#    print("Cannot divide by zero")
    print(e)
 
print("Thank you")
'''

'''
try:
    a= int(input("Enter the value of a: "))

except Exception as e:
    #print(e)
    print("Only integer inputs allowed ")
'''

'''
def divide_numbers(a, b):
    try:
        result = a / b
        print(f"Result: {result}")
    except ZeroDivisionError:
        print("Error: You cannot divide by zero.")
    except TypeError:
        print("Error: Please enter valid numbers, not text.")
    except:
        print("Error: Something else went wrong.")

    print("Program continues running normally!\n")


# 1. Triggers ZeroDivisionError
divide_numbers(10, 0)

# 2. Triggers TypeError
divide_numbers(10, "two")

# 3. No error
divide_numbers(10, 2)
'''


# Raising Exceptions
'''
a = int(input("Enter the value of First number: "))
b = int(input("Enter the value of Second number: "))

if(b == 0):
    raise ZeroDivisionError("Our program is not meant to divide numbers by zero")
else:
    print(f"The divison value is {a/b}")
'''


#Try with else clause       Goes into the `else` block if the `try` block runs successfully without creating an exception. 
'''
try:
    a = int(input("Enter the value of First number: "))
    print(a)

except Exception as e:
    print(e)

else:                                    # This executed only when try is successfull
    print("Running inside else block")
'''


# Try with Finally      finally is executed no matter what, even if the return is triggered in the function
'''
def main():
    try: 
       a = int(input("Enter the value of First number: "))
       print(a)
       return 
    except Exception as e:
        print(e)
        return
    finally:
        print("No matter, finally will always run")

main()
'''

# Advance Errors and exception

#a = 5 + '10'    # Gives TypeError 
#import rishabjfbaskiu  # Gives ModuleNotFoundError
#a = 5
#b = c   # Gives NameError
#a = [1,2,3]
#a.remove(5)
#print(a)  # Gives ValueError
# IndexError is index is not available
# KeyError if the key doesn't exists in dictonary
# ZeroDivisionError
x = -5
# if x < 0:
#     raise Exception("x should be positive")
# assert (x >=0), "x should not b positive"    # assert raises the AssertionError

try:
    a = 5/0
except:
    print("An error happend")
try:
    a = x/5
    b = 5 + '10'
except ZeroDivisionError as e:
    print(e)  
except TypeError as e:
    print(e)
else:
    print("Sab changa see")


# Defining our own exceptions
class ValueTooHighError(Exception):
    print("Rishabh is crazyy for astrology")
    pass
class ValueTooSmallError(Exception):
    def __init__(self, message, value):
        self.message = message
        self.value = value
    def __str__(self):
        return f"{self.message}: {self.value}"

def test_value(x):
    if x > 100:
        raise ValueTooHighError("An error is generated")   # raise ValueTooHighError
    if x < 10:
        raise ValueTooSmallError('Too small too small', x)
try:
    test_value(3)
except ValueTooHighError as e: 
    print(e)
except ValueTooSmallError as e:
    print(e)


# -------------------------------------------------------------------------------------------------------------------------

#Global variable
'''
a = 89

def fun():
    global a
    a = 33
    print(a)

fun()
print(a)
'''


# -------------------------------------------------------------------------------------------------------------------------

# Enumerate      The `enumerate` function adds a counter to an iterable and returns it. 
'''
list1 = [1,2,3,4,5]

for index,value in enumerate(list1):
    print(f"The item number at index {index} is {value}")
'''

# -------------------------------------------------------------------------------------------------------------------------
# List Comprehension
'''
l = [1,2,3,4,5]

square_l = [i*i for i in l]
print(square_l)
'''

# Tomorrows Commit
# -------------------------------------------------------------------------------------------------------------------------

# Lambda Function

# def sqaure(a):             Normal function
#     return a*a
# b = 9
# print(sqaure(b))

'''
square  = lambda x : x*x       # Lambda Function
print(square(6))

sum = lambda a,b,c : a + b + c
print(sum(1,2,3))

points2D = [(1,2), (15,1), (5, -1), (10,4)]
points2D_sorted = sorted(points2D, key=lambda x: x[1]) # Sorts according to second argument to    #points2D_sorted = sorted(points2D)
print(points2D)
print(points2D_sorted)

# map(func, seq)
a = [1,2,3,4,5]
b = map(lambda s: s*2, a)     # c = [x*2 for x in a]
print(list(b))                # print(c)
'''

# -------------------------------------------------------------------------------------------------------------------------

# Join Methods
'''
l = ["Apples", "Banana", "Mango"]
print(l)
final = ' : '.join(l)
print(final)
'''


# -------------------------------------------------------------------------------------------------------------------------

# Map   Using one function for all the elements 
'''
l = [1,2,3,4,5]

sqaure  = lambda x : x*x

ans = map(sqaure, l)
print(list(ans))
'''
# -------------------------------------------------------------------------------------------------------------------------

# Filter   It filter the rrequired from the input, where as map just applies the required function
'''
l = [1,2,3,4,5,6,7,8,9,10]

def even(n):
    if n%2 == 0:
        return True
    return False

ans = map(even, l)
print(list(ans))

onlyEven = filter(even, l)
print(list(onlyEven))
'''


# -------------------------------------------------------------------------------------------------------------------------

# Reduce    It applies a rolling computation to sequential pair of elements 
'''
from functools import reduce
l = [1,2,3,4,5]
sum = lambda a, b: a+b
print(reduce(sum, l))       # ((((1+2) + 3)  + 4) + 5) = 15
'''

















