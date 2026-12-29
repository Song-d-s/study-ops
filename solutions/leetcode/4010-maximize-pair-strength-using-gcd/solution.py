class Solution:
    def maxPairStrength(self, nums: list[int]) -> int:
        from math import gcd

        # A repeated value paired with itself scores 1. A pair of
        # distinct values always scores more, if such a pair exists.
        values = sorted(set(nums), reverse=True)
        best = 1
        for i, x in enumerate(values):
            if x * x <= best:
                break
            for j in range(i + 1, len(values)):
                y = values[j]
                product = x * y
                if product <= best:
                    break
                best = max(best, product // (gcd(x, y) ** 2))
        return best
