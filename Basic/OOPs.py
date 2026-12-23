'''
class employee:            # Class Defination
            
    language = "Hindi and English"      # Defining Class Attributes 
    salary = 1200000

    def getinfo(self):           #Defining Mehod of the class           
        print(f"The language is {self.language}. The salary is {self.salary}")
 #If here `self` is not used, then it generates the error, as when this function is called below, 
 # it is giving the argument of its object. So we need `self` or any word to take the argument to take that argument.

  
    @staticmethod       # If no attributes  is/are to be used in a function, then we can declare a static method. 
    def getname():      # It does not require any argument
        print("Good morningg GOkuldham!")





# Rishabh = employee()
# Rishabh.name = "Rishabh Ghuwalewala"         # This is an Object/Instance attribute 
# # print(Rishabh.name, Rishabh.salary)
# Rishabh.getinfo()         # or employee.getinfo(Rishabh)
# Rishabh.getname()


Mahaveer = employee()
Mahaveer.name = "Mahaveer Kankaliya"    # Instance attribute take priority over class attribute during assignment and retrival
print(Mahaveer.name, Mahaveer.salary)
Mahaveer.getinfo()         # or employee.getinfo(Rishabh)
Mahaveer.getname()         # If the instance attribute of name is not define then it will give the error

'''





'''
class employee:          
    name = 'Raja'       
    language = "Hindi and English"      
    salary = 1200000

    def __init__(hmm, name = None, languge = None, salary = None):     # Constrcutor, It is called automatically when the object is created 
        if name is not None:
            hmm.name = name
        if languge is not None:    # If it is `None`, then Python takes the value from the class attribute. 
            hmm.language = languge
        if salary is not None:
            hmm.salary = salary
        # hmm.name = name
        # hmm.language = languge
        # hmm.salary = salary
        print(f"Name is {hmm.name}. Language is {hmm.language}. Salary is {hmm.salary}")  

# Anything in python which starts from __something__ is called Dunder method
 

    def getinfo(self):                 
        print(f"The language is {self.language}. The salary is {self.salary}")

    @staticmethod      
    def getname():      
        print("Good morningg GOkuldham!")

Rishabh = employee('Rishabh', 'Hindi', 120000)       # As soon as I run this, the constructor is executed 
Rishabh.getinfo()



Saiayam = employee() # It means the default value of the class attribute.
'''

# Problem 1

'''
class Programmer:
    name = 'Rishabh'
    department = "Backhand"
    salary = 12000000

    def __init__(self, name = None, department = None ,salary = None):
        if name is not None:
            self.name = name
        if department is not None:    # If it is `None`, then Python takes the value from the class attribute. 
            self.department = department
        if salary is not None:
            self.salary = salary
        print("Constructor is called")
        # self.name=name
        # self.department=department
        # self.salary=salary
    
    def getinfo(self):
        print(f"Name is {self.name}, Department is {self.department}")

Rishabh = Programmer()
Rishabh.getinfo()
'''


#Problem 2
'''
class calculator:
    num = 5
    def __init__(self,num = None):
        if num is not None:
            self.num = num
        print("Object is created")

    def square(self):
        print(f"Square of the number is: {self.num * self.num}")

    @staticmethod
    def greet():
        print("Hello user")

Rishabh = calculator(7)
Rishabh.greet()
Rishabh.square()
'''


# Problem 5

# import random

# class Train:


    
#     def __init__(self, trainNo):
#         self.trainNo = trainNo

#     def getFare(self, fro, to):
#         print(f"The ticket fare of train number {self.trainNo} from {fro} to {to} is {random.randint(234, 2352)}")

#     def book(self, fro, to):
#         print(f"Ticket is booked in train no: {self.trainNo} from {fro} to {to}")

#     def status(self):
#         print(f"The train no {self.trainNo} is on time")

# t = Train(23524)
# t.book("Ahmedabad", "Mumbai")
# t.getFare("Ahmedabad", "Mumbai")
# t.status()



# Logically correct version
'''
from random import randint
class train:

    
   
    def __init__(self,name = "Rishabh Ghuwalewala, "):
        
        self.Username = name
        self.booking_id = randint(1111, 9999)
        self.trainNo = None

        print(f"Booking id for {self.Username} the booking id is {self.booking_id}")

    def getFare(self, fro, to):
        self.trainNo = randint(000000,999999)
        print(f"The ticket fare of train number {self.trainNo} from {fro} to {to} is {randint(234, 2352)}")

    def book(self, fro, to):
        if self.trainNo is None:
            print("No train selected yet!")
        elif fro == to:
            print("Invalid journey!")
        else:
            print(f"Ticket is booked in train no: {self.trainNo} from {fro} to {to}")

    def status(self):
        if self.trainNo is None:
            print("No train selected yet!")
        else:
            print(f"Train {self.trainNo} is running on time")

Nikita = train('Nikita')
Nikita.getFare("Ahmedabad", "Mumbai")
Nikita.book("Ahmedabad", "Mumbai")
Nikita.status()
'''