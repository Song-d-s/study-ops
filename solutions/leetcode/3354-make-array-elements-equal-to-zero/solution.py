class Solution:
    def countValidSelections(self, nums):
        left, right = 0, sum(nums)
        ans = 0
        for x in nums:
            if not x:
                ans += max(0,2-abs(left-right))
            left += x
            right -= x
        return ans
