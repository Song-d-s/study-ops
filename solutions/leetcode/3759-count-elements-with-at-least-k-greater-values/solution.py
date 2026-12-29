class Solution:
    def countElements(self, nums, k):
        if not k:
            return len(nums)
        bound = sorted(nums)[-k]
        return sum(x<bound for x in nums)
