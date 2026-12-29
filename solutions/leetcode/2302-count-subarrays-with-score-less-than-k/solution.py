class Solution:
    def countSubarrays(self, nums, k):
        total = ans = i = 0
        for j,x in enumerate(nums):
            total += x
            while total*(j-i+1)>=k:
                total -= nums[i]
                i += 1
            ans += j-i+1
        return ans
