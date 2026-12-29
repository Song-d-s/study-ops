class Solution:
    def minTime(self, times):
        times.sort()
        n=len(times)
        ans=0
        while n>3:
            a,b=times[:2]
            ans+=times[n-1]+min(a+2*b,2*a+times[n-2])
            n-=2
        return ans+(sum(times[:3]) if n==3 else times[n-1])
