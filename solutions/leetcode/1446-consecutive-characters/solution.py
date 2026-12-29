class Solution:
    def maxPower(self, s):
        best = curr = 1
        for a, b in zip(s, s[1:]):
            curr = curr + 1 if a == b else 1
            best = max(best, curr)
        return best
