file = open("./subjects.txt", "r" , encoding="UTF-8")
print(file.readline(),end="")
print(file.readline(), end="")
file.close()