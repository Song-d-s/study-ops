for _ in range(int(input())):
    from collections import Counter
    n=int(input())
    a=Counter(map(int,input().split()))
    p=sorted(x for x in a for i in range(a[x]//2))
    print(p[-1]*p[-2] if len(p)>=2 else -1)
