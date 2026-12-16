with open("./marks.txt", "r", encoding="UTF-8") as file:
    for i in file:
        result = "Fail"
        text = i.split()
        marks = int(text[1])
        if marks >= 40:
            result = "Pass"
        with open("./result.txt", "a" , encoding="UTF-8") as res:
            res.write(f"{text[0]} {result}\n")
        res.close()
    file.close() 