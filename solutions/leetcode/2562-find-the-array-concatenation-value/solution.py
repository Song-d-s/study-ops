class Solution:
    def findTheArrayConcVal(self, nums):
        n = len(nums)
        total = nums[n//2] if n % 2 else 0
        for i in range(n//2):
            total += int(str(nums[i]) + str(nums[-1-i]))
        return total
