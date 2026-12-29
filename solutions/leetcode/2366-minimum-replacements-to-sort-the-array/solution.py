class Solution:
    def minimumReplacement(self, nums):
        limit = nums[-1]
        ans = 0
        for x in nums[-2::-1]:
            parts = (x+limit-1)//limit
            ans += parts-1
            limit = x//parts
        return ans
