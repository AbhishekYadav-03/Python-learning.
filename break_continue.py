#break in loops Q1
'''i = 1
while i<=5:
    print(i)
    if(i == 3):
        break
    i+=1
#break in loops Q2
    
    tup = (1,4,9,16,25,36,64,81,100) #tuple
x = 64
i = 0 #initialisation
while i < len(tup):
  if(tup[i] == x):
    print("found at index",i)
    break
  else:
    print ("finding")
  i+=1'''

  #continue in loops
i = 0
while i<=5:
    if(i == 3):
        i+=1
        continue#skip
    print(i)
    i+=1