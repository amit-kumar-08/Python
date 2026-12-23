#==================================Question 1==================================
student = {
    "name": "Amit",
    "roll_no": 18,
    "course": "B.TECH",
    "city": "Bangalore"
}

for key in student.keys():
    print(key)
for value in student.values():
    print(value)


#==================================Question 2==================================
countries = {
    "India": "New Delhi",
    "Pakistan": "Islamabad",
    "Australia": "Canberra",
    "japan": "Tokyo",
    "Italy": "Rome"
}

for i, j in countries.items():
    print(f"The capital of {i} is {j}.")


#==================================Question 3==================================
book = {
    "title": "Python Basics", 
    "author": "R. Sharma", 
    "price": 450
}
print(book.get("title"))
print(book.get("price"))
print(book.get("publisher","Not Available"))


#==================================Question 4==================================
cart = {
    "Iphone": 1,
    "Keyboard": 5,
    "Mouse":4,
    "MacBook":1
}

print(cart)
cart.clear()
print(cart)


#==================================Question 5==================================
marks = {
    "Math": 99,
    "Science": 100,
    "English": 95,
    "Hindi": 98,
    "Social Science": 87
}

highest = 0
lowest = 100
total = 0
count = 0
for val in marks.values():
    count += 1
    total += val
    if val > highest:
        highest = val
    if val < lowest:
        lowest = val

print(f"Total: {total}, Average: {total/count}, Highest Mark: {highest}, Lowest Mark: {lowest}")

#==================================Question 6==================================
products = {
    "Iphone": 50000,
    "Laptop": 90000,
    "Modi": 0,
    "Chair": 200,
    "Table": 500
}

p = input("Enter product name to get it's Price:- ").capitalize()

print(products.get(p,"Product not found"))


#==================================Question 7==================================
fruits = {"Apple": 120, "Banana": 50, "Mango": 90}
name = input("Enter Fruit name:- ").capitalize()
for i in fruits.keys():
    if i == name:
        print("Name Match")
        break
else:
    print("Not match")

price = int(input("Enter price:- "))
for j in fruits.values():
    if j == price:
        print("Price Match")
        break
else:
    print("Not match")


#==================================Question 8==================================
employees = {
    "Abhay": 50000,
    "shivam":40000,
    "achal": 45000,
    "kaif":38000,
    "aarav":80000
}

count = 0
for i,j in employees.items():
    if j > 40000:
        count += 1
        print(i) 

print(count, "Employees earn more than 40000 ruppes.")


#==================================Question 9==================================
numbers = {"a": 11, "b": 24, "c": 37, "d": 48, "e": 50}

for i,j in numbers.items():
    if j % 2 == 0:
        print(i,j,"Even value")

for i,j in numbers.items():
    if j % 2 != 0:
        print(i,j,"Odd value")


#==================================Question 10==================================
price = {"Pen": 10, "Notebook": 50, "Bag": 700, "Bottle": 250}
quantity_sold = {"Pen": 120, "Notebook": 45, "Bag": 8, "Bottle": 20}

total_revenue = 0
for i,j in price.items():
    for k,l in quantity_sold.items():
        if i == k:
            print(k+":",j*l)
            total_revenue += j*l
print("Total Revenue:",total_revenue)



#==================================Question 11==================================
students = {
    "Aisha": {"Maths": 85, "Science": 96, "English": 78},
    "Rahul": {"Maths": 62, "Science": 58, "English": 70},
    "Meena": {"Maths": 95, "Science": 92, "English": 98}
}

for i,j in students.items():
    total = 0
    print(i,end="  ",)
    for f in j.values():
        total += f
        print(f,end=" ")
    print(f"Total: {total}, Percentage: {(total/3)}")

#==================================Question 12==================================
highest = 0
s = ""
for i,j in students.items():
    total = 0    
    for h in j.values():
        total += h 
    if total > highest:
        highest = total
        s = i
    
print(s+": ",highest)



#==================================Question 13==================================
products = {
    "Iphone": 8,
    "Laptop": 12,
    "Bag": 20,
    "Chair": 15,
    "Table": 9
}

for i,j in products.items():
    if j < 10:
        print(i)
total = 0
for k in products.values():
    total += k
print("Total stock:",total)


#==================================Question 14==================================
contact = {
    "Anil": "984245XXXX",
    "Atul": "944435XXXX",
    "Aman": "784545XXXX",
    "Arman": "864125XXXX",
    "Aayush": "968445XXXX",
}

while True:
    print(f""" 
=====================
    Contact List
=====================
1. Search a contact
2. Show all names
3. Show all contacts
4. Delete all contacts
5. Exit
""")

    choice = int(input("Enter your choice:- "))

    match choice:
        case 1:
            name = input("Enter name to search: ")
            print("Contact:",contact.get(name,"Contact not found"))
        case 2:
            print("==All Names==")
            for i in contact:
                print(i)
        case 3:
            print("==All Contacts==")
            for h,j in contact.items():
                print(f"{h}: {j}") 
        case 4:
            contact.clear()
            print("All contact deleted")
        case 5:
            print("Exiting contact list...")
            break
        case _:
            print("Please enter a valid choice!!")


#==================================Question 15==================================
menu = {
    "Pizza": 250,
    "Burger": 80,
    "Noddles": 100,
    "Bada Pav": 40,
    "Daveli": 40
}
order = {}
total_bill = 0
while True:
    print("\n===Menu===")
    for i,j in menu.items():
        print(f"{i}:  {j} rupees")


    print("\n===Choose===")
    print("1. Order")
    print("2. Exit")
    choice = int(input("Enter your choice:- "))

    match choice:
        case 1:
            dishes = input("Enter dishes name:- ").lower()
            Quantity = int(input("Enter dish's Quantity:- "))
            order[dishes] = Quantity
        case 2:
            print("Exiting...")
            break
        case _:
            print("invalid choice!")

for dish,qty in order.items():
    for i in menu:
        if dish == i.lower():
            price = menu.get(i)
            total_bill += price*qty 

print("Your Order:- ",order)
order.clear()
print(order)
print("\n=====Final Bill=====")
print(f"Total Bill=  {total_bill}")















