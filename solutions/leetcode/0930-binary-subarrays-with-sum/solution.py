class Solution:
    def numSubarraysWithSum(self,nums,goal):
        from collections import Counter
        seen=Counter({0:1})
        ans=s=0
        for x in nums:
            s+=x
            ans+=seen[s-goal]
            seen[s]+=1
        return ans
