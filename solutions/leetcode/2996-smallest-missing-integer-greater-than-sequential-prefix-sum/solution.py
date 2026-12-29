class Solution:
    def missingInteger(self, nums):
        candidate = nums[0]
        for a,b in zip(nums,nums[1:]):
            if b != a+1:
                break
            candidate += b
        seen = set(nums)
        while candidate in seen:
            candidate += 1
        return candidate
