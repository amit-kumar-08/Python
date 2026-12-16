with open("./source.txt", "r", encoding="UTF-8") as file:
    text = file.read()
    file.close()

with open("./destination.txt", "w", encoding="UTF-8") as des:
    des.write(text)