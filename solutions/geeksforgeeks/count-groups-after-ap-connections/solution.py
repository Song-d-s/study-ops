class Solution:
    def findComponents(self, n, arr):
        p=list(range(n+1))
        def root(x):
            while p[x]!=x:
                p[x]=p[p[x]]
                x=p[x]
            return x
        end=[[0]*d for d in range(11)]
        ans=n
        for a,d,k in sorted(arr):
            r=a%d
            stop=a+d*k
            start=max(a,end[d][r])
            if start>=stop: continue
            end[d][r]=stop
            u=root(start)
            for j in range(start+d,stop+1,d):
                v=root(j)
                if u!=v:
                    p[v]=u
                    ans-=1
        return ans
