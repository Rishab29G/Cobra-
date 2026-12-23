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