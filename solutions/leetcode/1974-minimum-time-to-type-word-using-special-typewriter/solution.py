class Solution:
    def minTimeToType(self, word):
        prev = ord('a')
        total = len(word)
        for c in word:
            gap = abs(ord(c) - prev)
            total += min(gap,26-gap)
            prev = ord(c)
        return total
