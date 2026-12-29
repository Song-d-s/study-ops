a,b,c,d=map(int,input().split())
x,y=abs(a-b),abs(c-d)
print("First" if x<y else "Second" if y<x else "Both")
