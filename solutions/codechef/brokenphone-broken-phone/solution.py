for _ in range(int(input())):
    a,b=map(int,input().split())
    print("REPAIR" if a<b else "NEW PHONE" if b<a else "ANY")
