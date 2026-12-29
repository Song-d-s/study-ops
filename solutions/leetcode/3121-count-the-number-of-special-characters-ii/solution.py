class Solution:
    def numberOfSpecialChars(self, word):
        from string import ascii_lowercase
        return sum(0<=word.rfind(c)<word.find(c.upper()) for c in ascii_lowercase)
