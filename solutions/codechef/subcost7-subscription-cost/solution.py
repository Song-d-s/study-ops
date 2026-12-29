for _ in range(int(input())):
    a,b,c=map(int,input().split())
    print(min(a,3)*b+max(0,a-3)*c)
