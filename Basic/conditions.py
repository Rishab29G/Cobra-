''' a = int(input('Input the number '))
print(a)

# if(a > 11) : print(f"{a} is greater than 11")
if(a > 11) : print(a, 'is greater than 11')
# if(a > 11) : print(str(a) + ' is greater than 11')

elif(a < 10 and a > 5) : print(a, "is lesser 10 and greater than 5")

else : print("not valid")
'''

# Problem 1

''' a = int(input("Input the number 1 "))
print(a)
b = int(input("Input the number 2 "))
print(b)
c = int(input("Input the number 3 "))
print(c)
d = int(input("Input the number 4 "))
print(d)

if(a >= b and a >= c and a >= d) : print(f"{a} is the greatest number")

elif(b >= a and b >= c and b >= d) : print(f"{b} is the greatest number")

elif(c >= a and c >= b and c >= d) : print(f"{c} is the greatest number")

else : print(f"{d} is the greatest number")
'''

# Problem 2
'''
print("Enter the marks out of 150")

sub1 = int(input("Input the makrs of subject 1: "))
sub2 = int(input("Input the makrs of subject 2: "))
sub3 = int(input("Input the makrs of subject 3: "))

total_precentage = ((sub1 + sub2 + sub3)*100)/450

if((total_precentage*100)/450 >= 40 and (sub1*100)/150 >= 33 and (sub2*100)/150 >= 33 and (sub3*100)/150 >= 33) :
    print("You have passed successfully ")
else : print("You have failed ")
'''

# Problem 3
'''
a = "make a lot of money"
b = "subscribe now"
c = "buy now"
d = "click this"

message = input(" Enter your message: ").lower()

if((a in message) or (b in message) or (c in message) or (d in message)) : 
   print("It's a scam")

else : print("It is not a scam. ")
'''

#Problem 4
'''
a = input("Enter your message: ")
if (len(a) < 10): print("Their shoud be 10 characters minimum")
else : print("Valid password")
'''

# Problem 5
'''
xyz = ['Apple', '79', '84', 'Banana']

n = input("Enter the word: ")

if(n in xyz) : print("The word is in the list")

else : print("The word is not in the list")
'''

# Problem 7

a = "Rishabh"

b = input("Enter the sentence: ")

if(a in b) : print("Rishabh is in the sentence ")

else : print("Rishabh word is not in the string ")