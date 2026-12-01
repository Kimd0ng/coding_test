from itertools import combinations

while True:
    numlist = list(map(int, input().split(" ")))
    
    if numlist[0] == 0:
        break

    rlist = numlist[1:]

    for comb in combinations(rlist, 6):
        print(*comb)

    print()