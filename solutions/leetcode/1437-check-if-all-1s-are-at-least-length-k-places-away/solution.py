class Solution:
    def kLengthApart(self, nums, k):
        prev = -k - 1
        for i, x in enumerate(nums):
            if x:
                if i - prev <= k:
                    return False
                prev = i
        return True
