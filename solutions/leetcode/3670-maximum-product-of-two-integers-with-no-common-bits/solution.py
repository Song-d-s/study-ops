class Solution:
    def maxProduct(self, nums):
        size = 1<<max(nums).bit_length()
        dp = [0]*size
        for x in nums:
            dp[x] = x
        bit = 1
        while bit<size:
            for start in range(bit,size,2*bit):
                for i in range(start,start+bit):
                    if dp[i-bit]>dp[i]:
                        dp[i] = dp[i-bit]
            bit *= 2
        return max(x*dp[(size-1)^x] for x in nums)
