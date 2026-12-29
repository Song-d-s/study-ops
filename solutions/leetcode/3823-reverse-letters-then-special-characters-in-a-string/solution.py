class Solution:
    def reverseByType(self, s):
        letters = [c for c in s if c.isalpha()]
        other = [c for c in s if not c.isalpha()]
        return ''.join(letters.pop() if c.isalpha() else other.pop() for c in s)
