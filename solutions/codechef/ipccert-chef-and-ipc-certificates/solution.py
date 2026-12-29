n,m,k=map(int,input().split())
ans=0
for _ in range(n):
    *times,q=map(int,input().split())
    ans+=sum(times)>=m and q<=10
print(ans)
