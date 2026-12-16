with open("./story.txt", "r", encoding= "UTF-8") as file:
    words = file.read().split()
    file.close()
print(words)
print(len(words))