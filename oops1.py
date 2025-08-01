# OOPS
#clss creating.......

'''class Student:
    name = "Abhiydv"
    roll = "23BTCSE04"
    section = "A"

#object creating......

s1 = Student()
print(s1.name)
print(s1.roll)
print(s1.section)

#__init__() function...

# default constructors

class Student:
 #def __init__(self):
    #pass

#paramatric construtore

 def __init__(self, name, marks, roll):
     self.name = name
     self.marks = marks
     self.roll = roll
     print("adding new student in Database..")

s1 = Student("karan",97,4)
print(s1.name, s1.marks, s1.roll)#adding new student in Database..
                                  #karan 97 4
s2 = Student("Abhi",99,5)        #adding new student in Database..
print(s2.name, s2.marks, s2.roll)#Abhi 99 5

#Methods 

#Q1 -- crerat students clss thst tsakes name and marks of three subjects as arguments in constructor.Then creat a method to print the AVERAGE

class Student:
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks

    def get_avg(self):
        sum = 0
        for val in self.marks:
            sum += val
        print("Hi", s1.name, "your avg marks is", sum/3)

s1 = Student("karan", [65,75,86])
s1.get_avg()

#we can chage directly our attibute value

s1.name = "Abhishek yadav"
s1.get_avg()'''

#Q2 -- create account class with 2 attributes - balance and account no. creat methods for debit, credit and print the balance.

class Account:
        def __init__(self, bal, acc):
            self.balance = bal
            self.account_no = acc

           #debit method
        def debit(self, amount):
            self.balance -= amount
            print("Rs.", amount, "was debited")
            print("total balance = ",self.get_balance())
            
            #credit method
        def credit(self, amount):
            self.balance += amount
            print("Rs.", amount, "was credited")
            print("total balance = ",self.get_balance())

        def get_balance(self):
            return self.balance
            
            

acc1 = Account(10000, 12345)
acc1.debit(1000)
acc1.credit(2000)
acc1.debit(5000)
acc1.credit(8000)