class Solution:
    def minRotations(self, s: str) -> int:
        position = cost = 0
        for digit in map(int, s):
            distance = abs(digit - position)
            cost += min(distance, 10 - distance)
            position = digit
        return cost
