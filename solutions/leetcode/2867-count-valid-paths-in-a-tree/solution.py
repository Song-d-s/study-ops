class Solution:
    def countPaths(self, n, edges):
        prime = [False,False]+[True]*(n-1)
        for i in range(2,int(n**0.5)+1):
            if prime[i]:
                for j in range(i*i,n+1,i):
                    prime[j] = False
        g = [[] for _ in range(n+1)]
        for a,b in edges:
            g[a].append(b)
            g[b].append(a)
        q = [(1,0)]
        for i,p in q:
            for j in g[i]:
                if j!=p:
                    q.append((j,i))
        one = list(map(int,prime))
        zero = [1-v for v in one]
        ans = 0
        for i,p in q[:0:-1]:
            ans += one[i]*zero[p]+zero[i]*one[p]
            if prime[p]:
                one[p] += zero[i]
            else:
                one[p] += one[i]
                zero[p] += zero[i]
        return ans
