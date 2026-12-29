class Solution:
    def prefixesDivBy5(self, nums):
        ans = []
        mod = 0
        for x in nums:
            mod = (2 * mod + x) % 5
            ans.append(mod == 0)
        return ans
