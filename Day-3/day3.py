def rec(intList, a, start): 
    length = len(intList)

    if a == 0:
        return ""
    
    
    digit = -1
    limit = length - a
    index = start
    for i in range(start, limit+1):
        if intList[i] > digit:
            digit = intList[i]
            index = i

    return str(digit) + rec(intList, a - 1, index + 1)

sum = 0

with open("Day-3/input.txt") as file:
    for line in file:
        digits = [int(i) for i in line.strip()]
        sum += int(rec(digits, 12, 0))

    print(sum)

            
