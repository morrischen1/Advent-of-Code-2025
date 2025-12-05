txt = "Day-5/input.txt"
freshList = []
ingredients = []
count = 0
with open(txt) as file:
    for line in file:
        line = line.strip()
        if "-" in line:
            freshList.append(line)

        elif line == "":
            continue
        elif isinstance(int(line), int):
            for interval in freshList:
                temp = interval.split("-")
                if int(temp[0]) <= int(line) and int(line) <= int(temp[1]):
                    count += 1
                    break

print(count)
