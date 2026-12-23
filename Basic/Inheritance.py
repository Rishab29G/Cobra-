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