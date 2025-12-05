matrix = []

with open("Day-4/input.txt") as file:
    for line in file:
        temp = line.strip()
        matrix = matrix + [[str(i) for i in temp]]

moved = True
#add empty border
height = len(matrix)
width = len(matrix[0])

topFrame = [["." for i in range(width+2)]]
bottomFrame = topFrame

newMatrix = []

for i in matrix:
    n = ["."] + i + ["."]
    newMatrix.append(n)

newMatrix = topFrame + newMatrix + bottomFrame

total = 0
while(True):
    noChange = True
    for i in range (1, len(newMatrix)-1):
        for j in range (1, len(newMatrix[0])-1):
            cnt = 0
            for a in range(j-1, j+2):
                if newMatrix[i-1][a] == "@":
                    cnt += 1
            if newMatrix[i][j-1] == "@":
                cnt += 1
            if newMatrix[i][j+1] == "@":
                cnt += 1
            for b in range(j-1, j+2):
                if newMatrix[i+1][b] == "@":
                    cnt += 1
            if newMatrix[i][j] == "@" and cnt < 4:
                newMatrix[i][j] = "X"    
                noChange = False  
                total += 1
    if noChange == True:
        break
    

print(total)  