class Solution:
    def distinctAverages(self, nums):
        a = sorted(nums)
        return len({a[i]+a[-1-i] for i in range(len(a)//2)})
