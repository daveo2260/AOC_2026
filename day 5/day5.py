from math import floor

with open("day 5/input.txt") as f:
    inputs = f.read()
inputs = inputs.split()
#print(inputs)

def parse(inp, command):
    result = inp
    if command == "[oct]":
        result = oct(inp)[2:]
    elif command == "[bksp]":
        if len(str(inp)) == 1:
            result = 0
        else:
            result = str(inp)[:-1]
    elif len(command) == 3:
        result = str(result) + command[1]
    elif len(command) == 4:
        result = floor(eval(str(inp) + command[1:-1]))
    else:
        result = str(inp).replace(command[1], command[-2])
    result = int(result)
    #print(result, command)
    if int(result) > 9999:
        return 0
    else:
        return result

found = {0}
# Parse requirements for each input
#for i in range(1):
#    for input in inputs:
#        current = found.copy()
#        for num in current:
#            found.add(parse(num, input))

for i in range(3):
    current = found.copy()
    for num in current:
        for input in inputs:
            found.add(parse(num, input))
total = 0
for item in found:
    total += item
print("Part A:", total)

found = {0}
previous = set()
while found != previous:
#for i in range(2):
    previous = found.copy()
    current = found.copy()
    for num in current:
        for input in inputs:
            found.add(parse(num, input))

total = 0
for item in found:
    total += item
print("Part B:", total)

