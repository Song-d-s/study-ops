for _ in range(int(input())):
    a,b,c,x=map(int,input().split())
    print("YES" if a+b+c-min(a,b,c)>=x else "NO")
