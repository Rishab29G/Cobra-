# While loops

# i = 1 

# while(i < 6) : 
#     print(i)
#     i += 1

# Print the content of list using while loop

# li = [1, 23, 'Ram', 'Radhe', 56.904, True]
# a = len(li)
# print(a)
# i = 0
# while (i < a ) :
#     print(li[i])
#     i += 1

# For loops

# for i in range(5):  # The `range` function in Python is used to generate a sequence of numbers. We can also specify the start, stop, and step size. 
#      print(i)

# for i in range(1, 20, 3):     # range(start, end, step size)
#     print(i)

# Print the content of list using for loop

# li = [1, 23, 'Ram', 'Radhe', 56.904, True]

# for i in li:                             # for i in range(0, a):         
#      print(i)                             #     print(li[i])

# Iterating the string

# s = "Rishabh Ghuwalewala"
# for i in s:
#     print(i)


# for loop with else

# li = [1, 23, 'Ram', 'Radhe', 56.904, True]

# for i in li:
#     print(i)
# else:
#     print("Khatam hai bro, khatam") # This is printed when the loop is exhausts


# Break 

# for i in range(50):
#     print(i)
#     if(i == 9):
#        break      # 'break' is used to come out of the loop when encountered. It instructs the program to exit the loop

# Contine 

# for i in range (6):
#     if(i == 4):
#             continue    # Continue is used to stop the current iteration and continue with the next iteration, Basically it skips the iteration  
#     print(i)
    
# Pass 

# for i in range(100):
#      pass    # It is a null statement in Python. It instructs to do nothing

# i = 0
# while(i < 19):
#     print(i)
#     i += 1


# Problem 1

# a = 10

# for i in range(1,11):
#     print(a*i)

# Problem 2

# l = ["Harry", "Soham", "Sachin", "Rahul"]

# for i in l:
#     if (i.startswith('S')) : print(f"Hell {i}") 

# Problem 3

# a = 10
# i = 1
# while (i <= 10) :
#     print(f"{a} x {i} = {a*i}")
#     i += 1

# Problem 4

# n = 19

# for i in range(2, n):
#     if(n%i == 0):
#         print("Number is not prime")
#         break
# else: print("Number is prime")


# Problem 5

# n = 8
# i = 1
# a = 0
# while(i <= n):
#     a = a + i
#     i += 1
# print(a)


# Problem 6

# fact = 5
# ans = 1
# for i in range(1, fact+1):
#     ans = ans * i

# print(ans)

# Probelm 7

n = 3
for i in range(1, n+1):
    for j in range(1, i+1):
        print('*', end='')
    print()