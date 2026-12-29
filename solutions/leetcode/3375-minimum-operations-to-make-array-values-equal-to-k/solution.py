class Solution:
    def minOperations(self, nums, k):
        if min(nums) < k:
            return -1
        return len(set(nums)-{k})
