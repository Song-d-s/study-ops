class Solution:
    def maxScore(self, s):
        score = s.count('1')
        best = 0
        for ch in s[:-1]:
            score += 1 if ch == '0' else -1
            best = max(best, score)
        return best
