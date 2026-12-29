class Solution:
    def countSubTrees(self,n,edges,labels):
        from collections import Counter
        g=[[] for _ in range(n)]
        for a,b in edges:
            g[a].append(b)
            g[b].append(a)
        ans=[0]*n
        counts=Counter()
        stack=[(0,-1,False)]
        while stack:
            i,p,done=stack.pop()
            c=labels[i]
            if done:
                ans[i]=counts[c]-ans[i]
            else:
                ans[i]=counts[c]
                counts[c]+=1
                stack.append((i,p,True))
                stack.extend((j,i,False) for j in g[i] if j!=p)
        return ans
