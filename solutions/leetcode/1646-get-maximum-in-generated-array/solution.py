class Solution:
    def getMaximumGenerated(self, n):
        nums = [0,1]
        for i in range(2,n+1):
            nums.append(nums[i//2] + (nums[i//2+1] if i % 2 else 0))
        return max(nums[:n+1])
