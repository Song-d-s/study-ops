class Solution:
    def isValid(self, word):
        if len(word) < 3 or not word.isalnum():
            return False
        letters = {c.lower() for c in word if c.isalpha()}
        vowels = set('aeiou')
        return bool(letters & vowels) and bool(letters - vowels)
