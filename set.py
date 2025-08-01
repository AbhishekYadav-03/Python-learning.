'''collaction = {1,2,3,4,5}
set2 = {1,2,2,2,2}
print(collaction)
print(set2)  #give only (1,2)

null_set = set()
print(null_set)

#metods in set - 1

collaction = set()
collaction.add(1)
collaction.add(2)
collaction.add("abhi")
print(collaction)

#metods in set - 2
collaction.remove(2)
print(collaction)

#metods in set - 3

#collaction.clear()
#print(collaction)

#metods in set - 4

collaction.pop()
print(collaction)
print(collaction)'''

#set methods
#union
set1 = {1,2,3,}
set2 = {2,3,5}
print(set1.union(set2))
print(set1)
print(set2)
#intersection
set1 = {1,2,3,4}
set2 = {4,5}
print(set1.intersection(set2))
print(set1)
print(set2)