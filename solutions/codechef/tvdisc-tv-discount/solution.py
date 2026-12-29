for _ in range(int(input())):
    a,b,c,d=map(int,input().split())
    x,y=a-c,b-d
    print("First" if x<y else "Second" if x>y else "Any")
