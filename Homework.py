testdict = {"Codingal": 3, "is": 2, "best": 2, "for": 2, "Coding": 1}
print(testdict)
user = int(input("Enter what you want to find frequency of: "))
count = 0

for val in testdict.values():
    if val == user:
        count += 1

print(count)
