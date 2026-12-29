for _ in range(int(input())):
    a,b=map(int,input().split())
    print(b+max(0,b-a))
