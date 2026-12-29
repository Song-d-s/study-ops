class Solution:
    def minCost(self, nums, k):
        n = len(nums)
        dp = [0]+[float('inf')]*n
        for i in range(n):
            freq = [0]*n
            cost = dp[i]+k
            for j in range(i,n):
                x = nums[j]
                freq[x] += 1
                if freq[x]==2:
                    cost += 2
                elif freq[x]>2:
                    cost += 1
                dp[j+1] = min(dp[j+1],cost)
        return dp[n]
