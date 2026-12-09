with open("day 8/input.txt", "r") as f:
    inputs = f.read()
inputs = inputs.split()

seed = inputs[1]
start = int(inputs[4])
length = int(inputs[7])

word = seed
N = 1

while len(word) < start + length:
    selection = word[N-1:2*N - 1]
    selection = selection[::-1]
    word = word + selection
    N += 1

print("Part A:", word[start -1:start+length -1])

from math import sqrt, ceil

start += 100000000000000

def findLetter(n):
    length = len(seed)
    if n - length <= 0:
        return seed[n-1]
    x = ceil((sqrt(1 - 8*(length - n)) - 1) / 2)
    tri = x*(x+1) // 2
    #print(n, x, tri, x + tri + length - n)
    return findLetter(x + tri + length - n)

word = ""
for i in range(start, start+length):
    word += findLetter(i)
print("Part B:", word)