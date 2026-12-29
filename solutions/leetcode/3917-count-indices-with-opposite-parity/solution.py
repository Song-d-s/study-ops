class Solution:
    def countOppositeParity(self, nums: list[int]) -> list[int]:
        counts = [0, 0]
        result = [0] * len(nums)
        for i in range(len(nums) - 1, -1, -1):
            parity = nums[i] % 2
            result[i] = counts[1 - parity]
            counts[parity] += 1
        return result
