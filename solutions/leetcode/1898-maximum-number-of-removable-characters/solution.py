class Solution:
    def maximumRemovals(self,s,p,removable):
        time=[len(removable)+1]*len(s)
        for i,x in enumerate(removable,1): time[x]=i
        l,r=0,len(removable)
        while l<r:
            m=(l+r+1)//2
            j=0
            for i,c in enumerate(s):
                if time[i]>m and c==p[j]:
                    j+=1
                    if j==len(p): break
            if j==len(p): l=m
            else: r=m-1
        return l
