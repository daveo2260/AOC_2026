with open("day 7/test_input.txt", "r") as f:
    inputs = f.read()
inputs = inputs.split("\n")

#print(inputs)
points = {}

input1 = inputs.copy()
for input in input1:
    point = input[:input.index(" ")]
    if "at" in input:
        start = input.index("at") + 3
        mid = input.index(",")
        points[point] = (int(input[start:mid]), int(input[mid + 1:]))
        inputs.remove(input)

while "SHOVEL" not in points:
    input1 = inputs.copy()
    for input in input1:
        seperate = input.split()
        if "from" in input and seperate[-1] in points:
            start = points[seperate[-1]]
            movement = seperate[2]
            index = movement.index(",")
            new = (start[0] + int(movement[:index]), start[1] + int(movement[index+1:]))
            points[seperate[0]] = new
            inputs.remove(input)
        elif "from" in input and seperate[0] in points:
            start = points[seperate[0]]
            movement = seperate[2]
            index = movement.index(",")
            new = (start[0] - int(movement[:index]), start[1] - int(movement[index+1:]))
            points[seperate[-1]] = new
            inputs.remove(input)
        if "between" in input and seperate[-3] in points and seperate[-1] in points:
            point1 = points[seperate[-3]]
            point2 = points[seperate[-1]]
            newPoint = ((point1[0] + point2[0]) // 2, (point1[1] + point2[1]) // 2)
            points[seperate[0]] = newPoint
            inputs.remove(input)
        elif "between" in input and seperate[0] in points and seperate[-1] in points:
            point1 = points[seperate[0]]
            point2 = points[seperate[-1]]
            difference = (point1[0] - point2[0], point1[1] - point2[1])
            newPoint = (point1[0] + difference[0], point1[1] + difference[1])
            points[seperate[-3]] = newPoint
            inputs.remove(input)
            #print(((newPoint[0] + point2[0]) // 2, (newPoint[1] + point2[1]) // 2) == point1)
        elif "between" in input and seperate[-3] in points and seperate[0] in points:
            point1 = points[seperate[0]]
            point2 = points[seperate[-3]]
            difference = (point1[0] - point2[0], point1[1] - point2[1])
            newPoint = (point1[0] + difference[0], point1[1] + difference[1])
            points[seperate[-1]] = newPoint
            inputs.remove(input)
            #print(((newPoint[0] + point2[0]) // 2, (newPoint[1] + point2[1]) // 2) == point1)
        
            
shovel = points["SHOVEL"]
print(f"PART A: {shovel[0]},{shovel[1]}")

with open("day 7/input.txt", "r") as f:
    inputs = f.read()
inputs = inputs.split("\n")

index = 0
places = {}
arr = []
Xs = []
Ys = []
b = []

for input in inputs:
    seperate = input.split()
    if "at" in input:
        if seperate[0] in places:
            ind = places[seperate[0]]
            newLine = [0] * index
            #newLine[ind] = seperate[0]
            newLine[ind] = 1
            arr.append(newLine)
        else:
            index += 1
            newLine = [0] * index
            #newLine[-1] = seperate[0]
            newLine[-1] = 1
            arr.append(newLine)
            places[seperate[0]] = index - 1
        start = input.index("at") + 3
        mid = input.index(",")
        b.append([int(input[start:mid]), int(input[mid + 1:])])
    if "from" in input:
        if seperate[0] in places:
            ind = places[seperate[0]]
            newLine = [0] * index
            #newLine[ind] = seperate[0]
            newLine[ind] = 1
        else:
            index += 1
            newLine = [0] * index
            #newLine[-1] = seperate[0]
            newLine[-1] = 1
            places[seperate[0]] = index - 1
        if seperate[-1] in places:
            ind = places[seperate[-1]]
            #newLine[ind] = seperate[-1]
            newLine[ind] = -1
        else:
            index += 1
            #newLine.append(seperate[-1])
            newLine.append(-1)
            places[seperate[-1]] = index - 1
        arr.append(newLine)
        movement = seperate[2]
        moveI = movement.index(",")
        b.append([int(movement[:moveI]), int(movement[moveI+1:])])

    if "between" in input:
        if seperate[0] in places:
            ind = places[seperate[0]]
            newLine = [0] * index
            #newLine[ind] = seperate[0]
            newLine[ind] = 2
        else:
            index += 1
            newLine = [0] * index
            #newLine[-1] = seperate[0]
            newLine[-1] = 2
            places[seperate[0]] = index - 1
        if seperate[-1] in places:
            ind = places[seperate[-1]]
            #newLine[ind] = seperate[-1]
            newLine[ind] = -1
        else:
            index += 1
            #newLine.append(seperate[-1])
            newLine.append(-1)
            places[seperate[-1]] = index - 1
        if seperate[-3] in places:
            ind = places[seperate[-3]]
            #newLine[ind] = seperate[-3]
            newLine[ind] = -1
        else:
            index += 1
            #newLine.append(seperate[-3])
            newLine.append(-1)
            places[seperate[-3]] = index - 1
        arr.append(newLine)
        b.append([0,0])
    

maxLen = len(arr[-1])
for i in range(len(arr)):
    arr[i] = arr[i] + [0] * max(0, maxLen - len(arr[i]))

n = len(arr[0])
row = 0
pivot = {}

for j in range(n):
    if row >= len(arr):
        break

    items = [arr[i][j] for i in range(row, len(arr))]
    index, value = max(enumerate(items), key = lambda x: abs(x[1]))
    index += row

    if value == 0:
        continue

    if index != row:
        arr[row], arr[index] = arr[index], arr[row]
        b[row], b[index] = b[index], b[row]
    arr[row] = [v / value for v in arr[row]]
    b[row] = [v / value for v in b[row]]

    for i in range(len(arr)):
        if i != row:
            factor = arr[i][j]
            if factor != 0:
                arr[i] = [arr[i][j] - factor * arr[row][j] for j in range(len(arr[row]))]
                b[i] = [a - factor * p for a, p in zip(b[i], b[row])]
    pivot[j] = row
    row += 1

j = places["X"]
if j in pivot:
    x, y = b[pivot[j]]
    print(f"Part B: {round(x)},{round(y)}")