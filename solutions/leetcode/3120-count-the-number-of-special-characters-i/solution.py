class Solution:
    def numberOfSpecialChars(self, word):
        seen = set(word)
        return sum(c.islower() and c.upper() in seen for c in seen)
