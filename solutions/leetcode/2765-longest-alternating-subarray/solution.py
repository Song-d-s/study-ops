class Solution:
    def alternatingSubarray(self, nums):
        length, best = 1, -1
        for a,b in zip(nums,nums[1:]):
            if b-a == (1 if length%2 else -1):
                length += 1
            else:
                length = 2 if b == a+1 else 1
            if length > 1:
                best = max(best,length)
        return best
