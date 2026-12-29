class Solution:
    def reinitializePermutation(self,n):
        if n==2: return 1
        i=2
        ans=1
        while i!=1:
            i=(i*2)%(n-1)
            ans+=1
        return ans
