for _ in range(int(input())):
    a,b=map(int,input().split())
    print("Z" if a<50 else "F" if b<50 else "A")
