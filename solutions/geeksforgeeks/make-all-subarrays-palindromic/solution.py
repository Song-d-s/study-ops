class Solution:
    def minOperation(self, arr):
        from bisect import bisect_right
        n=len(arr)
        ans=sum((i//2)*(n-i+1) for i in range(2,n+1))
        groups={}
        for j,x in enumerate(arr):
            pos,pref=groups.setdefault(x,([],[0]))
            k=bisect_right(pos,n-j)
            ans-=pref[k]+(len(pos)-k)*(n-j)
            pos.append(j+1)
            pref.append(pref[-1]+j+1)
        return ans
