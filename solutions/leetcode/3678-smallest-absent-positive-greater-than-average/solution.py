class Solution:
    def smallestAbsent(self, nums):
        x = max(1,sum(nums)//len(nums)+1)
        seen = set(nums)
        while x in seen:
            x += 1
        return x
