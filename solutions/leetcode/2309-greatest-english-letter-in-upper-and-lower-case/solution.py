class Solution:
    def greatestLetter(self, s):
        chars = set(s)
        return max((c for c in chars if c.isupper() and c.lower() in chars), default='')
