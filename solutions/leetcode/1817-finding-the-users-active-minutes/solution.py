class Solution:
    def findingUsersActiveMinutes(self,logs,k):
        from collections import defaultdict
        d=defaultdict(set)
        for i,t in logs: d[i].add(t)
        out=[0]*k
        for a in d.values(): out[len(a)-1]+=1
        return out
