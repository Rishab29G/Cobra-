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