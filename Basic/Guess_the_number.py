'''
import random 
n = random.randint(1,100)
guesses = 0

for i in range(1,100):
    guesses += 1
    a = int(input("Guess the number: "))
    if a > n: 
        print("Lower number please")
    elif a < n:
        print("Higher number please")
    else: 
        print("Congratulations! you have guess the number")
        break

print(f"Total guesses were {guesses}")
'''

import random
n = random.randint(1,50)
guesses = 0
a = -1
while(a != n):
    a = int(input("Guess the number: "))
    if (a > n): 
        print("Lower number please")
    else:
        print("Higher number please")
    guesses += 1

print(f"Total guesses were {guesses}")