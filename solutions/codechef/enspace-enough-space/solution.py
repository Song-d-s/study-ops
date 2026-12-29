for _ in range(int(input())):
    a,b,c=map(int,input().split())
    print("YES" if b+2*c<=a else "NO")
