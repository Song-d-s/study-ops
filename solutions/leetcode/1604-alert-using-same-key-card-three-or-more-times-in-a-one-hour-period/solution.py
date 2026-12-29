class Solution:
    def alertNames(self,keyName,keyTime):
        from collections import defaultdict
        d=defaultdict(list)
        for x,t in zip(keyName,keyTime):
            d[x].append(int(t[:2])*60+int(t[3:]))
        ans=[]
        for x,a in d.items():
            a.sort()
            if any(v-u<=60 for u,v in zip(a,a[2:])): ans.append(x)
        return sorted(ans)
