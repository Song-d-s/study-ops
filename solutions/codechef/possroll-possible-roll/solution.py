a,b,c=map(int,input().split())
print("YES" if b<=c<=a*b and c%b==0 else "NO")
