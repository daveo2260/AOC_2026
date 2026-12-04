with open("day 3/input.txt", "r") as f:
    inputs = f.read()
inputs = inputs.split()

count = 0
#rows
for i in range(len(inputs)):
    #columns
    for j in range(len(inputs[i])):
        current = inputs[i][j]
        if current == '#':
            for k in range(min(len(inputs) - i, len(inputs[i]) - j)):
                
                if k > 0 and inputs[i][j+k] == "#" and inputs[i+k][j] == "#" and inputs[i+k][j+k] == "#":
                    count += 1                 
print("Part A:", count)


#Part B
count = 0
found = set()

hashes = {(x, y) for x, row in enumerate(inputs) for y, value in enumerate(row) if value == '#'}
#pairs = [[(x1, y1), (x2, y2)] for (x1, y1) in hashes for (x2, y2) in hashes if (x1,y1) != (x2, y2)]
#pairs = {tuple(sorted(p)) for p in pairs}
#print(pairs)

def rotate(first, second):
    newPoint = (second[0] - (first[1] - second[1]), second[1] + (first[0] - second[0]))
    newPair = [(second), newPoint]
    return newPoint, newPair

for x1, y1 in hashes:
    for x2, y2 in hashes:
        if (x1, y1) == (x2, y2):
            continue
        dx, dy = x2 - x1, y2 - y1
        p3 = (x2 - dy, y2 + dx)
        p4 = (x1 - dy, y1 + dx)
        if p3 in hashes and p4 in hashes:
            square = tuple(sorted([(x1, y1), (x2, y2), p3, p4]))
            found.add(square)

print("Part B:", len(found))