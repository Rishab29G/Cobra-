# Walrus Operator    :=    (Allows you to assign values to variables as part of an expression.)
'''
if (n := len([1,2,3,4,5])) > 3:
    print(f"The list is too long ({n} elements, expected <= 3)")

print(n)
'''
# -------------------------------------------------------------------------------------------------------------------------

# Types Defination in Python.  
# Type hints are added using the colon (:) syntax for variables and the -> syntax for ftncion return types.


n : int = 5

name : str = "Rishabh Ghuwalewala"

def sum(a : int, b : int) -> int:
    return a+b

print(sum(3,4))



