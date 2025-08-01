# while loops
#question1=print from 1 to 10
'''i = 1
while i<=10:
  print(i)
  i+=1

  #question1=print multiplication table of input number n
n =int(input("Enter value of  n : "))
i=1
while i<=10:
    print(n*i)
    i+=1

#question2= print the given lists using loops  #travershing
    
nums = [1,4,9,16,25,36,64,81,100]

index = 0
while index < len(nums):
       print(nums[index])
       index+=1

 #question3= search a number from given tuple

tup = (1,4,9,16,25,36,64,81,100) #tuple
x = 64
i = 0 #initialisation
while i < len(tup):
  if(tup[i] == x):
    print("found at index",i)
  else:
    print ("finding")
  i+=1
#Q4 - find sum of first n natural number.

n = int(input("enter the number: "))
sum = 0
i = 1
while i<=n:
  sum += i
  i += 1
print("total sum = ",sum)'''
#Q2 - find sum of first n natural number.

n = int(input("enter the number: "))
fact = 1
i = 1
while i<= n:
    fact *= i
    i+=1
print ("factorial = ",fact)

 
  







#for loops

'''list = [1,2,3,4,5,6,7,8,9]

for nums in list:  #traversing one by one sequentially
    print(nums)

    #for loops with else is basically optional for end the program

    list = [1,2,3,4,5,6,7,8,9]

for nums in list:  #traversing one by one sequentially
    print(nums)
else:
    print("end code")

#Q1

#search for a number x using loops

nums = (1,4,9,16,25,36,49,64,81,100)
x = 64


idx = 0
for el in nums:
    if(el == x):
     print(el)
     print("number found at idx :",idx)
    idx += 1

#Q2 - find sum of first n natural number.

n = int(input("enter the number: "))
sum = 0
for i in range(1, n+1):
  sum += i
print("total sum = ",sum)

#Q2 - find sum of first n natural number.
n = int(input("enter the number: "))
fact = 1
for i in range(1, n+1):
    fact *= i
print ("factorial = ",fact)'''