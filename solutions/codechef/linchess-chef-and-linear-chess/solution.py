for _ in range(int(input())):
    n,k=map(int,input().split())
    a=map(int,input().split())
    print(max((x for x in a if k%x==0),default=-1))
