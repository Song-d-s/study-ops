class Solution:
    def minMen(self, arr):
        n=len(arr)
        reach=[-1]*n
        for i,r in enumerate(arr):
            if r>=0:
                j=max(0,i-r)
                reach[j]=max(reach[j],i+r)
        end=best=-1
        ans=0
        for i,x in enumerate(reach):
            best=max(best,x)
            if i>end:
                if best<i: return -1
                ans+=1
                end=best
        return ans
