class Solution:
    def hasIncreasingSubarrays(self, nums, k):
        prev = cur = 0
        for i,x in enumerate(nums):
            if i and x <= nums[i-1]:
                prev,cur = cur,0
            cur += 1
            if cur >= 2*k or min(prev,cur) >= k:
                return True
        return False
