class Solution:
    def minDifference(self, arr):
        from itertools import accumulate
        p=[0]+list(accumulate(arr))
        n=len(arr)
        i,k=1,3
        ans=p[n]
        for j in range(2,n-1):
            while i+1<j and p[i]+p[i+1]<=p[j]: i+=1
            k=max(k,j+1)
            while k+1<n and p[k]+p[k+1]<=p[j]+p[n]: k+=1
            sums=(p[i],p[j]-p[i],p[k]-p[j],p[n]-p[k])
            ans=min(ans,max(sums)-min(sums))
        return ans
