a, b = input().split(" ")

count = [0] * len(b)

num = 51

for i in range(len(b) - len(a) + 1):
    temp = 0
    for j in range(len(a)):
        if not b[i + j] == a[j]:
            temp += 1
    num = min(num, temp)

print(num)