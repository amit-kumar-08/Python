total = 0
count = 0
with open("./marks.txt", "r", encoding="UTF-8") as file:
    for i in file:
        count += 1
        m = int(i)
        total += m
    file.close()
if total != 0:
    print("Total:",total)
    print("Average:",total/count)
else:
    print("No marks available")