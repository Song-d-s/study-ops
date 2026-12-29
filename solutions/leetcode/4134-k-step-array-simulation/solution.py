class Solution:
    def simulateArray(self, nums: list[int], k: int) -> list[int]:
        for _ in range(k):
            updated = nums.copy()
            for i in range(1, len(nums)):
                if nums[i - 1] <= nums[i]:
                    updated[i - 1] -= 1
                if nums[i - 1] < nums[i]:
                    updated[i] += 1
            nums = updated
        return nums
