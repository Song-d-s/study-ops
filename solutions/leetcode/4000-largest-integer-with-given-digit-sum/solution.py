class Solution:
    def largestInteger(self, n: int, s: int) -> int:
        if s > 9 * n:
            return -1
        result = 0
        for _ in range(n):
            digit = min(s, 9)
            result = result * 10 + digit
            s -= digit
        return result
