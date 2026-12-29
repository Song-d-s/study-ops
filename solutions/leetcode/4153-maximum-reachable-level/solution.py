class Solution:
    def maxLevel(self, x: int, fastRate: int, slowRate: int, t: int) -> int:
        if x < 70:
            needed = (70 - x) * fastRate
            if t < needed:
                return x + t // fastRate
            t -= needed
            x = 70
        return min(100, x + t // slowRate)
