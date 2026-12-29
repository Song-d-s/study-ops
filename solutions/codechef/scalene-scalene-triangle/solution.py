for _ in range(int(input())):
    a,b,c=map(int,input().split())
    print("YES" if len({a,b,c})==3 else "NO")
