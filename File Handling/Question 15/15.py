with open("./diary.txt", "a", encoding="UTF-8") as update:

    with open("./diary.txt", "r", encoding="UTF-8") as file:
        data = file.readlines()
        file.close()

    if data != []:
        if "\n" not in data[-1]:
            update.write("\nDay 2: Learned file handling")
        else:
            update.write("Day 2: Learned file handling")
    else:
        update.write("Day 1: Learned Python")
    update.close()