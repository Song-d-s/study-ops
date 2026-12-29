class Solution:
    def minOperations(self, nums):
        count = 0
        for x in nums:
            if x==count%2:
                count += 1
        return count
