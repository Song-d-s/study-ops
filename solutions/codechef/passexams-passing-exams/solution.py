for _ in range(int(input())):
    print("YES" if sum(x>=50 for x in map(int,input().split()))>=2 else "NO")
