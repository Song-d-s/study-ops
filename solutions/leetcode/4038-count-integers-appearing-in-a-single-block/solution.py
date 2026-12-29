class Solution:
    def countSpecialIntegers(self, nums: list[int]) -> int:
        from collections import Counter
        from itertools import groupby

        runs = Counter(value for value, _ in groupby(nums))
        return sum(count == 1 for count in runs.values())
