class Solution:
    def trimMean(self, arr):
        k = len(arr) // 20
        nums = sorted(arr)[k:len(arr)-k]
        return sum(nums) / len(nums)
