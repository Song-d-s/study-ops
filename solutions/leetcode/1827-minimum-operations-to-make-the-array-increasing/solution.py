class Solution:
    def minOperations(self, nums):
        prev = nums[0]
        changes = 0
        for x in nums[1:]:
            prev = max(x, prev+1)
            changes += prev-x
        return changes
