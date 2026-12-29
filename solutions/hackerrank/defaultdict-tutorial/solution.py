from collections import defaultdict
n,m = map(int,input().split())
pos = defaultdict(list)
for i in range(1,n+1):
    pos[input()].append(i)
for _ in range(m):
    print(*pos.get(input(),[-1]))
