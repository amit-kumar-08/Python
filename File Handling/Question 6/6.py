with open("./notes.txt", "r",encoding= "UTF-8") as file:
    lines = len(file.readlines())
    file.close()
print(f"Total Lines: {lines}")