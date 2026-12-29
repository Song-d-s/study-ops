for _ in range(int(input())):
    a,b,c=map(int,input().split())
    print("YES" if a*b<=1440*c else "NO")
