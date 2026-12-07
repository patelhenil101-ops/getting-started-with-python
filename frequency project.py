test = {'Codingal': 3, 'is': 2, 'best': 2, 'for': 2, 'Coding': 1}

print(test)

number = int(input("Enter a value: "))

count = 0

for value in test.values():
    if value == number:
        count += 1

print("Frequency:", count)