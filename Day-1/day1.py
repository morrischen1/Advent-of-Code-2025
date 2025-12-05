start = 50
current = start
password = 0

with open("Day-1/input.txt") as file:
    for line in file:
        dir = line[0]
        value = int(line[1:])

        cycles = value // 100
        password += cycles

        rest = value % 100

        if dir == "R":
            k = (100 - current) % 100
        else:  # L
            k = current

        if k == 0:
            k = 100  

        if k <= rest:
            password += 1

        if dir == "R":
            current = (current + rest) % 100
        else:
            current = (current - rest) % 100

print(password)