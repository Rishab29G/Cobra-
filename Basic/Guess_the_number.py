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
    elif a == n: 
        print("Congratulations! you have guess the number")
        break
    else:
        print("Invalid input")

print(f"Total guesses were {guesses}")