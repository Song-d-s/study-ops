a,b,c,d=map(int,input().split())
x=a*b*c-d**3
print("Cuboid" if x>0 else "Cube" if x<0 else "Equal")
