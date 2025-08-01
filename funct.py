
'''def calc_sum(a, b): #parameters
    return a+b

sum = calc_sum(2,3) #function call; arguments

print(sum)

def print_hello():
    print("hello")

print_hello()
print_hello()
print_hello()
print_hello()
print_hello()

#average of three number
def calc_avg(a,b,c):
    sum = a+b+c
    avg = sum/3
    print (avg)
    return avg

calc_avg(98,97,95)

#Q1-print lenght of list (list is the parameter)

cities = ["delhi","gurugao","noida","pune","mumbai","chennai"]
heroes = ["thor","tyt","rtty","rrtt","rrtt"]
print(heroes[0], end = " ")
print(heroes[1], end = " ")#for print in same line 

def print_len(list):
    print(len(list))

def print_len(list):
    for item in list:
        print(item, end = " ")

print_len(cities)
print_len(heroes)
print()

#Q2-print factorial of a number n. (n is parameter)

def cal_fact(n):
 fact = 1
 for i in range(1, n+1):
     fact *= i
 print(fact)
cal_fact(6)
cal_fact(7)
cal_fact(2)

#Q3--covert usd in to inr

def converter(usd_val):
    inr_val = usd_val * 83
    print(usd_val, "usd =", inr_val, "INR")

converter(1)
converter(73)'''
#Q4

def func_num(n):
    if(n%2 == 0):
        print("even")
    else:
        print("odd")
func_num(10)
func_num(11111)