class Solution:
    def numOfMinutes(self,n,headID,manager,informTime):
        teams=[[] for _ in range(n)]
        for i,p in enumerate(manager):
            if p>=0: teams[p].append(i)
        stack=[(headID,0)]
        best=0
        while stack:
            u,t=stack.pop()
            best=max(best,t)
            stack.extend((v,t+informTime[u]) for v in teams[u])
        return best
