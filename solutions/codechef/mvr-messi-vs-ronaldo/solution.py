a,b,c,d=map(int,input().split())
x=2*a+b-2*c-d
print("Messi" if x>0 else "Ronaldo" if x<0 else "Equal")
