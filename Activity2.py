testdict = {"one": 1, "two": 2, "three": 3, "four": 4, "five": 5}
print(testdict)
res = 0
K = 2

for i in testdict:
    if testdict[i] == K:
        res = res + 1

print(res)
