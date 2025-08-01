#delete 

'''class student:
    name = "Abhiydv"
    roll = "23BTCSE04"
    section = "A"

s1 = student()
#print(s1.name)
del s1
print(s1.name)

#private attribute
class Account:
    def __init__(self, acc_no, acc_pass):
     self.acc_no = acc_no
     self.__acc_pass = acc_pass

acc1 = Account("12345", "abcde")

print(acc1.acc_no)
print(acc1.__acc_no)#cant take access from out side of class.

#inheritance
class Car:
    @staticmethod
    def start():
        print("car started....")
    def close():
        print("car closed....")

class Toyotacar(Car):
    def __init__(self, name):
        self.name = name

car1 = Toyotacar("forchunar")
print(car1.name)
print(car1.start())#this is derived from PARENT or base called inheritance.

#super method
class Car:
    def __init__(self, type):
        self.type = type

    @staticmethod
    def start():
        print("car started....")
    def close():
        print("car closed....")

class Toyotacar(Car):
    def __init__(self, name,type):
        self.name = name
        super().__init__(type)
        super().start()#call the parent method or function by the help of super().method

car1 = Toyotacar("prius", "electric")
print(car1.type)

#class method

class Person:
    name = "anyoumus"

    @classmethod
    def changeName(cls, name):
        cls.name = name

p1 = Person()
p1.changeName("Abhishek yadav")
print(p1.name)
print(Person.name)

#@property - director

class Student:
    def __init__(self, phy, chem, maths):
        self.phy = phy
        self.chem = chem
        self.maths = maths
        self.percentage = str((self.phy + self.chem + self.maths) / 3) +"%"


    def calcpercentage(self):
        self.percentage = str((self.phy + self.chem + self.maths) / 3) +"%"

stud1 = Student(98, 67, 37)
print(stud1.percentage)

stud1.phy = 86
print(stud1.phy)
stud1.calcpercentage()
print(stud1.percentage)'''

#above method is good but we can do it easily by @property method

class Student:
    def __init__(self, phy, chem, maths):
        self.phy = phy
        self.chem = chem
        self.maths = maths
        
    @property
    def percentage(self):
        return str((self.phy + self.chem + self.maths) / 3) +"%"

stud1 = Student(98, 67, 37)
print(stud1.percentage)

stud1.phy = 86
print(stud1.phy)
print(stud1.percentage)