#Single Inheritance
'''
class Employee:
    name = 'Rishabh Ghuwalewala'
    company = "Laxmi Private and Coperate"

    def show(self):
        print(f"The name of the employee is {self.name} and works in company {self.company}")

class Programmer(Employee):
    company = "Laxmi Infotech Private and Coperate"
    language = 'python'
    def showlanguage(self):
        print(f"The name is {self.name} and the language which is used by this person is {self.language}")

a = Employee()
b = Programmer()
b.show()
b.showlanguage()
'''


# Multiple Inheritance

'''
class Employee:
    name = 'Rishabh Ghuwalewala'
    company = "Laxmi Private and Coperate"

    def show(self):
        print(f"The name of the employee is {self.name} and works in company {self.company}")

class Coder:
    domain = "AI Engineer"
    def jobrole(self):
        print(f"The Jor role of is {self.domain}")


class Programmer(Employee, Coder):
    company = "Laxmi Infotech Private and Coperate"
    language = 'python'
    def showlanguage(self):
        print(f"The name is {self.name} and the language which is used by this person is {self.language}")


a = Employee()
b = Coder()
c = Programmer()

a.show()
b.jobrole()
c.show()
c.showlanguage()
c.jobrole()
'''

# Multi Level Inheritance

'''
class Employee:
    name = 'Rishabh Ghuwalewala'
    company = "Laxmi Private and Coperate"

    def show(self):
        print(f"The name of the employee is {self.name} and works in company {self.company}")

class Coder(Employee):
    domain = "AI Engineer"
    def jobrole(self):
        print(f"The Jor role of is {self.domain}")

class Manager(Coder):
    workrole = "Manager"
    def position(self):
        print(f"The position of {self.name} is {self.workrole}")

a = Employee()
print(a.name)
# print(a.domain) Throws an error
b = Coder()
print(Coder.name)
# print(Coder.workrole)  Throws an error
c = Manager()
print(Manager.name, Manager.company, Manager.domain, Manager.workrole)
'''


# super() Method. It allows running the constructor of the parent class. It calls the constructor of base class
# super() method is used to access the method of a parent class/super class in a derived class


'''
class Employee:
    name = 'Rishabh Ghuwalewala'
    company = "Laxmi Private and Coperate"
    def __init__(self):
        print("The Employee constructor is called")
    def show(self):
        print(f"The name of the employee is {self.name} and works in company {self.company}")

class Coder(Employee):
    domain = "AI Engineer"
    
    def __init__(self):
        super().__init__()
        print("The Coder constructor is called")
    def jobrole(self):
        print(f"The Jor role of is {self.domain}")

class Manager(Coder):
    workrole = "Manager"
    def __init__(self):
        super().__init__()
        print("The Manager constructor is called")
    def position(self):
        print(f"The position of {self.name} is {self.workrole}")

a = Employee()
b = Coder()
c = Manager()
'''


# Class method      It strictly ensures the class attribute for object attribute value

'''
class Employee:
    a = 1

    @classmethod        # After writing classmethod we will strictly only see value of a = 1
    def show(cls):
        print(f"The value of class attribute is {cls.a}")

    def show2(cls):
            print(f"The value of class attribute is {cls.a}")

e = Employee()
e.a = 50
e.show2()        # It still showa the old value
e.show()
'''

# @Property          @property allows us to access a method like an attribute without parentheses.

'''
class Employee:

    @property
    def get_name(self):
        return "Rishabh Ghuwalewala"


e = Employee()

print(e.get_name)
'''

# @Setter
'''
class Employee:

    
    def __init__(self, name = "Rishabh Ghuwalewala"):
        self.name = name

    @property
    def get_name(self):
        print(f"The name is {self.name}")

    @get_name.setter
    def get_name(self, name):
        self.name = name
        
        


a = Employee("Rishabh")
a.get_name
a.get_name = "Hetvi"        # Gives error, if you haven't defined setter
a.get_name
'''


# Operator Overloading

'''
class Number:
    def __init__(self, n):
        self.n = n

    def __add__(self, other):
        return self.n + other.n

n = Number(1)
m = Number(2)

print(n+m)
'''


# Problem 1

'''
class two_dvector:

    def __init__(self, x = 0.0, y = 0.0):
        self.x = x
        self.y = y
        print("Constructed a 2d Vector")

    @property
    def show2d(self):
        print(f"Value of x: {self.x}; Valie of y: {self.y}")

class three_dvector(two_dvector):
    

    def __init__(self,x, y, z = 0.0):
        super().__init__(x, y)
        self.z = z
        print("Constructed a 3d Vector")

    @property
    def show3d(self):
        print(f"Value of x: {self.x}; Valie of y: {self.y}; Value of z: {self.z}")



a = two_dvector()
a.show2d

b = three_dvector(0 ,0 , 6.45)
b.show3d
'''

# Problem 2

'''
class Animal:

    def __init__(self, aname = 'Lion'):
        self.name = aname
        print(f"Animal name is {self.name}")

class Pets(Animal):

    def __init__(self, aname = 'Dog'):
        super().__init__(aname)
        print(f"Pet name is {self.name}")


class Dog(Pets):

    def __init__(self, aname='Dog'):
        super().__init__(aname)
        print(f"{self.name} is a pet type")

    @staticmethod
    def bark():
        print("Bhow Bhow Bhow Bhow")
        

# a = Animal("Lepord")
# b = Pets("Dog")
c = Dog("Dog")
c.bark()
'''

# Problem 3

'''
class Employee:

    def __init__(self, name , salary):
        self.fname = name
        self.fsalary = salary
        print(f"The name of the employee is {self.fname} and salary is {self.fsalary}")

    @property
    def increment(self):
        self.fsalary = self.fsalary * 1.25
        print(f"The new salary of {self.fname} is {self.fsalary}")

    @increment.setter
    def increment(self, a = 1.25):
        self.fsalary = self.fsalary * a
        print(f"The new salary of {self.fname} is {self.fsalary}")

a = Employee("Rishabh", 1000000)
# a.increment
a.increment = 3.4
'''

#Problem 4          @@@@@@ Important understanding in return type

'''
class Complex:

    def __init__(self, x = 0.0, y = 0.0):
        self.cx = x
        self.cy = y
    def __add__(self, other):
        return Complex((self.cx + other.cx), (self.cy + other.cy))

    def __str__(self):
        return f"{self.cx} + {self.cy}i"

    def __mul__(self, other):
            return Complex((self.cx * other.cx), (self.cy * other.cy))

a = Complex(3, 5)
b = Complex(3, 5)

print(a+b)
print(a*b)
'''

# Problem 5
'''
class Vector:

    def __init__(self, x = 0, y = 0, z = 0):
        self.x = x
        self.y = y
        self.z = z

    def __add__(self, other):
        result =  Vector((self.x + other.x), (self.y + other.y), (self.z + other.z))
        return result
    def __str__(self):
        return f"Vector({self.x}, {self.y}, {self.z})"
    def __mul__(self, other):
        result = Vector(self.x * other.x + self.y * other.y + self.z * other.z)
        return result
    
v1 = Vector(1,2,3)
v2 = Vector(4,5,6)

print(v1+v2)
print(v1*v2)
'''

# Problem 6
'''
class Vector:

    def __init__(self, x = 0, y = 0, z = 0):
        self.x = x
        self.y = y
        self.z = z

    def __add__(self, other):
        result =  Vector((self.x + other.x), (self.y + other.y), (self.z + other.z))
        return result
    def __str__(self):
        return f"({self.x}i + {self.y}j + {self.z}k)"
    def __mul__(self, other):
        result = Vector(self.x * other.x + self.y * other.y + self.z * other.z)
        return result
    
v1 = Vector(1,2,3)
v2 = Vector(4,5,6)

print(v1+v2)
print(v1*v2)
'''

# Problem 7
'''
class Vector:

    def __init__(self, x = 0, y = 0, z = 0):
        self.x = x
        self.y = y
        self.z = z

    def __add__(self, other):
        result =  Vector((self.x + other.x), (self.y + other.y), (self.z + other.z))
        return result
    def __str__(self):
        return f"Vector({self.x}, {self.y}, {self.z})"
    def __mul__(self, other):
        result = Vector(self.x * other.x + self.y * other.y + self.z * other.z)
        return result
    def __len__(self):
        return 3
    
v1 = Vector(1,2,3)
v2 = Vector(4,5,6)
print(len(v1))
print(v1+v2)
print(v1*v2)
'''

# Probelm 7.1 different solution
'''
class Vector:

    def __init__(self,l = 0):
  
        self.l = l



    def __len__(self):
        return len(self.l)
    
v1 = Vector([1,2,3])  # Given in form of list
v2 = Vector([4,5,6])
print(len(v1))
'''


