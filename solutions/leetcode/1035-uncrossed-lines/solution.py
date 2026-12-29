class Solution:
    def maxUncrossedLines(self,nums1,nums2):
        dp=[0]*(len(nums2)+1)
        for a in nums1:
            r=[0]
            for i,b in enumerate(nums2):
                r.append(dp[i]+1 if a==b else max(r[-1],dp[i+1]))
            dp=r
        return dp[-1]
