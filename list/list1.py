#Practice Question
#====================================Question 1====================================
numbers = [15, 52, 25, 65, 85]

print(numbers[0])
print(numbers[-1])


#====================================Question 2====================================
names = ["Aman", "Aditya", "Aadarsh", "Hariom", "Ram"]
names[1] = "Ankit"

print(names)


#====================================Question 3====================================
numbers2 = [15, 52, 25, 65, 85]

for i in numbers2:
    print(i)

#2nd Method
for k in range(len(numbers2)):
    print(numbers2[k])

#====================================Question 4====================================
numbers3 = [15, 52, 25, 65, 85]
numbers3.append(25)
print(numbers3)

numbers3.insert(1,236)
print(numbers3)

numbers3.extend([35,46,87])
print(numbers3)


#====================================Question 5====================================
numbers4 = [15, 52, 25, 65, 85]
numbers4.remove(52)
print(numbers4)

numbers4.pop()
print(numbers4)

#====================================Question 6====================================
numbers5 = [15, 52, 25, 65, 85]
print(52 in numbers5)


#====================================Question 7====================================
numbers6 = [15, 52, 25, 65, 85]

print(len(numbers6))


#====================================Question 8====================================
numbers5 = [15, 52, 25, 65, 85, 68, 98, 28, 45, 37]
print(numbers6[:6])


#====================================Question 9====================================
numbers7 = [15, 52, 25, 65, 85, 68, 98, 28, 45, 37]
print(numbers7[::2])

#====================================Question 10====================================
numbers8 = [15, 52, 25, 65, 85, 68, 98, 28, 45, 37]
print(numbers8[::-1])
print(numbers8)

#====================================Question 11====================================
matrix = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
] 

print(matrix[1][1])

#====================================Question 12====================================
for row in matrix:
    for value in row:
        print(value, end=" ")
    print()

#====================================Question 13====================================
mat = [
    [1, 2],
    [3, 4]
]

total = 0
for i in mat:
    for k in i:
        total += k

print(total)

#====================================Question 14====================================
a = [
    [1, 2],
    [3, 4]
]

b = [
    [5, 6],
    [7, 8]
]

result = [
    [0, 0],
    [0, 0]
]

for row in range(2):
    for column in range(2):
        result[row][column] = a[row][column] + b[row][column]

print(result)
