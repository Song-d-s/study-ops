class Solution:
    def largestSumCycle(self, edge):
        owner=[-1]*len(edge)
        pref=[0]*len(edge)
        best=-1
        for i in range(len(edge)):
            if owner[i]!=-1: continue
            x,total=i,0
            while x!=-1 and owner[x]==-1:
                owner[x]=i
                pref[x]=total
                total+=x
                x=edge[x]
            if x!=-1 and owner[x]==i: best=max(best,total-pref[x])
        return best
