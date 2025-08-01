info = {
    "key" : "value",
    "name" : "abhiyadav",
    "learn" : ["coading","c","python"],
    "price of python book" : 45.5,
    "age" : 20,
    "is_adult" : "true"
}
print(type(info))
print(info)

#for value ecess in dict

print(info["name"])

#for chane value in dict

info["name"] = "abhishek"

#to add in dict 
info["surname"] = "yadav"
print(info)

#null dict

null_dict = {}
null_dict["name"] = "abhi" #adding in null dict
print(null_dict)

#nested dictionaries
student = {
    "name" : "abhiydv",
    "subjects" : {
        "phy" : 89,
        "maths" : 78
    }
}
print(student["subjects"]["maths"])

#method of dictionary - 1

info = {
    "key" : "value",
    "name" : "abhiyadav",
    "learn" : ["coading","c","python"],
    "price of python book" : 45.5,
    "age" : 20,
    "is_adult" : "true",
}

print(info.keys())
print(list(info.keys()))
print(len(list(info.keys())))

#method of dictionary - 2

print(info.values())
print(list(info.values()))
print(len(list(info.values())))

#method of dictionary - 3

print(info.items())
print(list(info.items()))
print(len(list(info.items())))

#method of dictionary - 4

print(info["name"]) #eroor get hota h.
print(info.get("name")) #no error get in this method    #abhiyadav['a', 'b', 'h', 'i', 'y', 'a', 'd', 'a', 'v']
print(list(info.get("name")))  #['a', 'b', 'h', 'i', 'y', 'a', 'd', 'a', 'v']
print(len(list(info.get("name"))))   #9

#method of dictionary - 5
info = {
    "key" : "value",
    "name" : "abhiyadav",
    "learn" : ["coading","c","python"],
    "price of python book" : 45.5,
    "age" : 20,
    "is_adult" : "true",
}
new_dict = {"subjects" : "python",}
info.update(new_dict)
print(info)