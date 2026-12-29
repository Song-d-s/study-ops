class Solution:
    def limitOccurrences(self, nums: list[int], k: int) -> list[int]:
        size = 0
        for x in nums:
            if size < k or nums[size - k] != x:
                nums[size] = x
                size += 1
        del nums[size:]
        return nums
