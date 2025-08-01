num1,num2,num3 = int(input("enter first number :")), int(input("enter second number :")), int(input("enter third number :"))
if(num1 >= num2  and num2 >= num3):
    print("num1 is largest")
elif(num2 >= num3):
    print("num2 is largest")
else:
    print("num3 is largest")
