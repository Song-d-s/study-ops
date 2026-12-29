class Solution:
    def validPartition(self, nums):
        dp = [True]+[False]*len(nums)
        for i in range(2,len(dp)):
            a,b = nums[i-2],nums[i-1]
            dp[i] = a==b and dp[i-2]
            if i>=3 and dp[i-3]:
                x = nums[i-3]
                if x==a==b or x+1==a==b-1:
                    dp[i] = True
        return dp[-1]
