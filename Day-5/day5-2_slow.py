txt = "Day-5/input.txt"
freshList = []
ingredients = []
count = 0
with open(txt) as file:
    line_interval = 0
    for line in file:
        line = line.strip()
        if "-" in line:
            freshList.append(line)
            temp = line.split("-")
            if line_interval == 0:
                for digit in range(int(temp[0]), int(temp[1])+1):
                    count += 1
            else:
                for i in range(int(temp[0]), int(temp[1])+1):
                    for j in range(line_interval):
                        line_temp = freshList[j].split("-")
                        print(line_temp[0], line_temp[1])
                        print(i)
                        if int(line_temp[0]) <= i and i <= int(line_temp[1]):
                            print("already in list")
                            break
                            
                        else:
                            if j+1 == freshList.index(line):
                                count += 1
                                print("counted")
        line_interval += 1


print("Sum:", count)
