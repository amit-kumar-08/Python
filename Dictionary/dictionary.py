#Dictionary Assignment
#====================================Problem 1===============================
info = {}
name = input("Enter your name:- ")
age = int(input("Enter your age:- "))

info["Name"] = name
info["Age"] = age

print(info)

#====================================Problem 2===============================
info1 = {}
name = input("Enter your name:- ")
city = input("Enter your City:- ")

info1["Name"] = name
info1["City"] = city

print(info1["City"])


#====================================Problem 3===============================
product = {}
item = input("Enter item's name:- ")
price = int(input("Enter itme's price:- "))

product["Item"] = item
product["Price"] = price

print(product)
updated_price = int(input("Enter itme's updated price:- "))

product["Price"] = updated_price

print(product)


#====================================Problem 4===============================
info2 = {}
name = input("Enter your name:- ")
info2["Name"] = name
print(info2)

course = input("Enter your course name:- ")
info2["Course"] = course

print(info2)

#====================================Problem 5===============================
color = {'red': '#f00', 'green': '#0f0', 'blue': '#00f'}
color.pop("green")

print(color)


#====================================Problem 6===============================
sub_marks = {'Math': 90, 'Science': 85, 'English': 88}

for key, value in sub_marks.items():
    print(key , value)

#====================================Problem 7===============================
details = {'name': 'Arun', 'age': 20}

print(details.get("city", "Unknown"))


#====================================Problem 8===============================
item = {'book': 120, 'pen': 15, 'bag': 500}
total = 0

for i in item.values():
    total += i

print(total)


#====================================Problem 9===============================
dict1 = {'a': 1, 'b': 2}
dict2 = {'b': 5, 'c': 3}

dict1.update(dict2)

print(dict1)

#====================================Problem 10===============================
list1 = ["apple", "pear", "apple", "mango", "pear", "apple"]
dict3 = {}

dict3["apple"] = list1.count("apple")
dict3["pear"] = list1.count("pear")
dict3["mango"] = list1.count("mango")

print(dict3)

#====================================Problem 11===============================
mark = {'Asha': 82, 'Ravi': 95, 'Mina': 88}

heighest = 0
name = ""
for key, value in mark.items():
    if value > heighest:
        heighest = value
        name = key 
print(name,heighest)

#====================================Problem 12===============================
marks = {'Asha': {'Math': 90, 'Science': 85}, 'Ravi': {'Math': 78, 'Science': 92}}
#Ravi
#Science

print(marks["Ravi"]["Science"])


#====================================Problem 13===============================
id_s = {'Asha': 101, 'Ravi': 102, 'Mina': 103}

new_id =  {}
for i,j in id_s.items():
    new_id[j] = i    

print(id_s)
print(new_id)


#====================================Problem 14===============================
prod = {'tea': 40, 'juice': 60, 'water': 20, 'coffee': 80}
minimum = 60

for j in sorted(prod):
    if prod[j] >= minimum:
        print(j)


#====================================Problem 15===============================
dict1 = {'Sales': ['Asha', 'Ravi'], 'Tech': ['Mina', 'Ravi']}

new = {}
for department , employee in dict1.items():
    for i in employee:
        if i in new:
            new[i].append(department)
        else:
            new[i] = [department]
for j in sorted(new):
    print(f"{j}: {", ".join (new[j])}")

