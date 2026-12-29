class Solution:
    def findLengthOfShortestSubarray(self,arr):
        n=len(arr)
        j=n-1
        while j and arr[j-1]<=arr[j]: j-=1
        if not j: return 0
        ans=j
        for i in range(n):
            if i and arr[i]<arr[i-1]: break
            while j<n and arr[j]<arr[i]: j+=1
            ans=min(ans,j-i-1)
        return ans
