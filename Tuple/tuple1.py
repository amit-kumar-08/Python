#Practice problems
#=================================Question 1=================================
numbers = (1, 2, 3, 4, 5)
print(numbers)


#=================================Question 2=================================
details = ("Amit", 18, "Bangalore")
print(details[0])
print(details[1])
print(details[2])

#=================================Question 3=================================
fruits = ("Apple", "Mango", "papaya", "Banana", "Date", "guava")
print(fruits[0])
print(fruits[2])
print(fruits[-1])

#=================================Question 4=================================
numbers2 = (1, 2, 3, 4, 5, 6, 7, 8, 9, 10)
print(numbers2[2:7])


#=================================Question 5=================================
numbers2 = (1, 2, 3, 4, 5, 6, 7, 8, 9, 10)

print(numbers2[::-1])


#=================================Question 6=================================
tuple1 = (10, 20, 30)
tuple2 = (40, 50, 60)

print(tuple1 + tuple2)


#=================================Question 7=================================
print(tuple1*3)


#=================================Question 8=================================
tuple3 = (10, 20, 30, 40, 50, 60)

print(50 in tuple3)


#=================================Question 9=================================
tuple4 = (10, 20, 30, 40, 50, 60, 10)

print(tuple4.count(10))


#=================================Question 10=================================
tuple4 = (10, 20, 30, 40, 50, 60, 10)
print(min(tuple4))
print(max(tuple4))
print(sum(tuple4))



#=================================Question 11=================================
tuple5 = (10, 20, 30, 40, 50, 60)

for i in tuple5:
    print(i)


#=================================Question 12=================================
a = (10,)

print(type(a))

#=================================Question 13=================================
# tuple5 = (10, 20, 30, 40, 50, 60)

# tuple5[2] = 100              #TypeError: 'tuple' object does not support item assignment

# print(tuple5)


#=================================Question 14=================================
student = ("Aarav", 20, 85)

name, age, marks = student

print(name)   # Aarav
print(age)    # 20
print(marks)  # 85


#=================================Question 15=================================
a = 10
b = 20

a,b = b,a

print(a)
print(b)