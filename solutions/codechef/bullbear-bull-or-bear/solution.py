for _ in range(int(input())):
    a,b=map(int,input().split())
    print("PROFIT" if b>a else "LOSS" if b<a else "NEUTRAL")
