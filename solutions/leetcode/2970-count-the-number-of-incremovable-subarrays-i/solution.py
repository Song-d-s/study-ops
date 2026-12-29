class Solution:
    def incremovableSubarrayCount(self, nums):
        n = len(nums)
        total = 0
        for i in range(n):
            for j in range(i+1,n+1):
                rest = nums[:i] + nums[j:]
                total += all(a < b for a,b in zip(rest,rest[1:]))
        return total
