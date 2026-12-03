with open("day 2/input.txt", "r") as f:
    inp = f.read()

dist = {"r" : 0, "o" : 1, "y" : 2, "g" : 3, "b" : 4, "v" : 5}
counts = {"r" : 0, "v" : 0, "b" : 0, "g" : 0, "y" : 0, "o" : 0}

total = 0
previous = "r"
for char in inp:
    counts[char] += 1
    colDist = dist[char] - dist[previous]
    if colDist <= 0:
        colDist += 6
    total += colDist
    previous = char
print("Part A", total)

newTotal = 0
previous = "r"
for letter, count in list(counts.items()):
    if count > 0:
        distance = dist[letter] - dist[previous]
        if distance <= 0:
            distance += 6
        previous = letter
        newTotal += (distance) + (6 * (count - 1))
print(newTotal)
#order rvbgyo