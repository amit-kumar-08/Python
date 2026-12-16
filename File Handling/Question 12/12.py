with open("./raw.txt", "r", encoding="UTF-8") as file:
    for i in file:
        n = i.strip()
        if n != "":
            with open("./clean.txt", "a", encoding="UTF-8") as clean:
                clean.write(f"{n}\n")
                file.close