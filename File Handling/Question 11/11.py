with open("./numbers.txt", "r", encoding="UTF-8") as file:
    for i in file:
        m = int(i.strip())
        if m % 2 == 0:
            with open("./even.txt", "a", encoding="UTF-8") as even:
                k = str(m)
                even.write(f"{k}\n")
                even.close()
        else:
            with open("./odd.txt", "a", encoding="UTF-8") as odd:
                l = str(m)
                odd.write(f"{l}\n")
                odd.close()
    file.close()