class Solution:
    def minSumOfLengths(self,arr,target):
        n=len(arr)
        best=[n+1]*(n+1)
        l=s=0
        ans=n+1
        for i,x in enumerate(arr,1):
            s+=x
            while s>target:
                s-=arr[l]
                l+=1
            best[i]=best[i-1]
            if s==target:
                ans=min(ans,best[l]+i-l)
                best[i]=min(best[i],i-l)
        return ans if ans<=n else -1
