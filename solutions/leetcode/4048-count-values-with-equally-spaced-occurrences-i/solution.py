class Solution:
    def countSpecialIntegers(self, nums: list[int]) -> int:
        from collections import defaultdict

        positions = defaultdict(list)
        for i, x in enumerate(nums):
            positions[x].append(i)
        return sum(len(p) == 3 and p[0] + p[2] == 2 * p[1]
                   for p in positions.values())
