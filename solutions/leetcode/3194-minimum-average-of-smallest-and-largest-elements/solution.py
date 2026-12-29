class Solution:
    def minimumAverage(self, nums):
        nums.sort()
        return min((a+b)/2 for a,b in zip(nums,reversed(nums)))
