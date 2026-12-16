count = 0
with open("./message.txt", "r", encoding="UTF-8") as file:
    for i in file:
        if "python" in i.lower():
            count += 1
        
    file.close()
print("Occurrences:",count)