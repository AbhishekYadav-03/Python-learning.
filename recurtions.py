#recurtion
'''def show(n):
    if(n==0):
        return
    print(n)
    show(n-1)
    #print("end")

show(3)

#factorial of n in recusion

def fact(n):
    if(n==0 or n==1):  #base case
        return 1
    return fact(n-1) * n
print(fact(3))  # -> 3*2*1 = 6'''

#Q1 R.F to print sum of first n natural number

def calc_sum(n):
    if(n==0):
        return 0
    return calc_sum(n-1) + n

print(calc_sum(3))

#Q2  print all element in a list 
def print_list(list,idx=0):
    if(idx == len(list)):
        return
    print(list[idx])
    print_list(list,idx+1)
fruits = ["mango", "orange", "apple"]
print_list(fruits)
    