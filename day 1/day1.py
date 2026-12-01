with open("day 1/input.txt", "r") as f:
    inputs = f.read()
inputs = list(map(int, inputs.split()))

counts = {}
for input in inputs:
    counts[input] = counts.get(input, 0) + 1

biggest = [(-1, -1), (-1, -1), (-1, -1)]
for item in counts:
    count = counts.get(item)
    if biggest[2][1] == -1 or count > biggest[2][1]:
        biggest[2] = (item, count)
        biggest.sort(key=lambda x: x[1], reverse=True)

total = 1
for item, count in biggest:
    total *= item
print("Part A solution:", total)

l = max(counts.values()) + 1
smallest = [(l, l), (l, l), (l, l)]
for item in counts:
    count = counts.get(item)
    if smallest[2][1] == l or count < smallest[2][1]:
        smallest[2] = (item, count)
        smallest.sort(key=lambda x: x[1])

total = 1
for item, count in smallest:
    total *= item
print("Part B solution", total)