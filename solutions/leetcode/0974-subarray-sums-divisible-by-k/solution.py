class Solution:
    def subarraysDivByK(self,nums,k):
        from collections import Counter
        seen=Counter({0:1})
        ans=r=0
        for x in nums:
            r=(r+x)%k
            ans+=seen[r]
            seen[r]+=1
        return ans
