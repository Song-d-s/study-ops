class Solution:
    def minimumTime(self, nums1, nums2, x):
        n = len(nums1)
        dp = [0]*(n+1)
        for i,(b,a) in enumerate(sorted(zip(nums2,nums1)),1):
            for j in range(i,0,-1):
                dp[j] = max(dp[j],dp[j-1]+a+b*j)
        s,t = sum(nums1),sum(nums2)
        for i,v in enumerate(dp):
            if s+t*i-v<=x:
                return i
        return -1
