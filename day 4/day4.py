with open("day 4/input.txt", "r") as f:
    raw = f.read()
inputs = raw.split()
count = 0

for input in inputs:
    for i in range(1, len(input) + 1):
        splits = [input[j:i+j] + "?" * (i+j - len(input)) for j in range(0, len(input), i)]
        merged = [{row[j] for row in splits if row[j] != "?"} for j in range(i)]
        #print(splits)
        #print(merged)
        #print([len(x) for x in merged])
        if not any(len(x) > 1 for x in merged):
            count += i
            #print("FOUND", i)
            break

print("Part A:",count)

input = raw.replace("\n", "")

for i in range(1, len(input) + 1):
    splits = [input[j:i+j] + "?" * (i+j - len(input)) for j in range(0, len(input), i)]
    merged = [{row[j] for row in splits if row[j] != "?"} for j in range(i)]
    #print(splits)
    #print(merged)
    #print([len(x) for x in merged])
    if not any(len(x) > 1 for x in merged):
        count = i
        #print("FOUND", i)
        break

print("Part B:", count)