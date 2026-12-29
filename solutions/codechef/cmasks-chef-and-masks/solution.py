for _ in range(int(input())):
    a,b=map(int,input().split())
    print("CLOTH" if b<=10*a else "DISPOSABLE")
