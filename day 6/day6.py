from math import sqrt

with open("day 6/input.txt", "r") as f:
    inputs = f.read()
inputs = inputs.split()

nodes = {}
for input in inputs:
    index = input.find("-")
    start = int(input[:index])
    connections = list(map(int, input[index + 1:].split(",")))
    #print(input)
    for point in connections:
        nodes[start] = nodes.get(start, set())
        nodes[start].add(point)
        nodes[point] = nodes.get(point, set())
        nodes[point].add(start)

start = -1
next = -1
seen = set()
for node, cons in nodes.items():
    if len(cons) == 2:
        start = node
        next = list(cons)[0]  # noqa: RUF015
        seen.add(start)
        seen.add(next)
        break

size = int((sqrt(len(nodes.keys())) - 1) //2)
current = next

for i in range(1, size):
    for node in nodes[current]:
        if len(nodes[node]) == 3 and node not in seen:
            seen.add(node)
            current = node
            break

for node in nodes[current]:
    if len(nodes[node]) == 4 and node not in seen:
        seen.add(node)
        current = node
    seen.add(node)
seen.remove(current)

for i in range(1, size):
    for node in nodes[current]:
        newNode = nodes[node]
        if not any(con in seen for con in newNode):
            current = node
        else:
            seen.add(node)

print("PART A:", current)

size = int(sqrt(len(nodes.keys())))
map = [[0] * size for _ in range(size)]

start = -1
next = -1
seen = set()
for node, cons in nodes.items():
    if len(cons) == 2:
        start = node
        next = list(cons)[0]  # noqa: RUF015
        map[0][0] = start
        map[0][1] = next
        seen.add(start)
        seen.add(next)
        break

current = next
for i in range(1, size - 1):
    for node in nodes[current]:
        if len(nodes[node]) <= 3 and node not in seen:
            seen.add(node)
            map[0][i + 1] = node
            current = node
            break

for i in range(1, size):
    for j in range(size):
        adjacent = nodes[map[i-1][j]]
        unseen = [x for x in adjacent if x not in seen][0]  # noqa: RUF015
        seen.add(unseen)
        map[i][j] = unseen

co1 = (30, 47)
co2 = (59, 29)
co3 = (35, 56)
wanted = 2026
#co1 = (11, 20)
#co2 = (10, 22)
#co3 = (12, 20)
#wanted = 7

for i in range(size):
    for j in range(size):
        current = map[i][j]
        if current == 1:
            in1 = (i, j)
        elif current == 2:
            in2 = (i, j)
        elif current == 3:
            in3 = (i, j)
        elif current == wanted:
            inW = (i, j)

d1 = (in2[0] - in1[0], in2[1] - in1[1])
d2 = (co2[0] - co1[0], co2[1] - co1[1])
d3 = (in3[0] - in1[0], in3[1] - in1[1])
d4 = (co3[0] - co1[0], co3[1] - co1[1])

if d1[0] * d2[0] < 0 or d3[0] * d4[0] < 0:
    map.reverse()
if d1[1] * d2[1] < 0 or d3[1] * d4[1] < 0:
    for row in map:
        row.reverse()

for i in range(size):
    for j in range(size):
        current = map[i][j]
        if current == 1:
            in1 = (i, j)
        elif current == wanted:
            inW = (i, j)

dif = (inW[0] - in1[0], inW[1] - in1[1])
result = (co1[1] + dif[1], co1[0] + dif[0])
print("PART B", f"{result[0]},{result[1]}")