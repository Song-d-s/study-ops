for _ in range(int(input())):
    a,b=map(int,input().split())
    print("FIRST" if a<b else "SECOND" if b<a else "ANY")
