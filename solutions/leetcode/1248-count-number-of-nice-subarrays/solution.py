class Solution:
    def numberOfSubarrays(self,nums,k):
        from collections import Counter
        c=Counter({0:1})
        s=ans=0
        for x in nums:
            s+=x%2
            ans+=c[s-k]
            c[s]+=1
        return ans
