f = open("Day-2/input.txt")
line = (f.read())
list = (line).split(",")

sumInvalidID = 0

for r in list:
    interval = r.split("-")

    start = interval[0]
    end = interval[1]

    print("Range: ", r)

    start = int(start)
    end = int(end)
    for current in range(start, end + 1):

        string = str(current)
        
        limitIndexToCheck = len(string)//2


        for size in range(1, limitIndexToCheck + 1):
            if len(string) % size != 0:
                continue

            pattern = string[:size]
            repeated = pattern * (len(string) // size)

            if repeated == string:
                print("InvalidID", string)
                sumInvalidID += current
                break

        current += 1

print(sumInvalidID)

