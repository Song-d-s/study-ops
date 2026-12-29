class Solution:
    def isAdjacentDiffAtMostTwo(self, s: str) -> bool:
        return all(abs(ord(x) - ord(y)) <= 2 for x, y in zip(s, s[1:]))
