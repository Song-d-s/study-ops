for _ in range(int(input())):
    a,b,c,d=map(int,input().split())
    x=a+c*d-b
    print("overflow" if x>0 else "filled" if x==0 else "unfilled")
