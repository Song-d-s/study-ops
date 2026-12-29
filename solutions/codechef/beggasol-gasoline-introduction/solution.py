for _ in range(int(input())):
    n=int(input())
    reach=0
    for i,f in enumerate(map(int,input().split())):
        if i>reach: break
        reach+=f
    print(reach)
