class Solution:
    def splitArray(self, nums):
        n = len(nums)
        right = n-1
        while right and nums[right-1]>nums[right]:
            right -= 1
        total = sum(nums)
        left = 0
        best = float('inf')
        for i in range(n-1):
            if i and nums[i]<=nums[i-1]:
                break
            left += nums[i]
            if i+1>=right:
                best = min(best,abs(total-2*left))
        return best if best<float('inf') else -1
