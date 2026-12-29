for _ in range(int(input())):
    a,b=map(int,input().split())
    d=2*a-5*b
    print("Chocolate" if d>0 else "Candy" if d<0 else "Either")
