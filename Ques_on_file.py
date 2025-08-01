#Q1 - write some text in file by creating file
'''with open("pactice.txt","w") as f:
    f.write("Hi everyone\nwe are learning file I/O")
    f.write("\nusing python.\nI like programming in python.")

#Q2 - now replace occourance of python with java
with open("pactice.txt","r") as f:
        data = f.read()
new_data = data.replace("python","Java")
print(new_data)

with open("pactice.txt","w") as f:
        data = f.write(new_data)

#Q3 - waf to search if "learning" word is exist in the file or not.
def cheak_for_word(): 
 word = "learning"
 with open("practice.txt") as f:
        data = f.read()
        if(data.find(word) != -1):
         print("Found")
        else:
              print("Not Fount")

cheak_for_word()

#Q4 - waf to find in which line the word "learning" occur first.print  -1 if word not found

def cheak_for_line(): 
 word = "learning"
 data = True
 line_no = 1
 with open("practice.txt","r") as f:
    while data:
        data = f.readline()
        if(word in data):
          print(line_no)
          return
        line_no+=1
 return -1

print(cheak_for_line())'''

#Q5 - write some numbers in a file separated by comma and print the count of even numbers

count = 0
with open("number.txt","r") as f:
    data = f.read()
    print(data)

    nums = data.split(",")
    for val in nums:
        if(int(val) % 2 == 0):
            count+=1
print(count)