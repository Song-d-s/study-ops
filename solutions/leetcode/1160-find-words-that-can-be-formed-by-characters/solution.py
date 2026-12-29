class Solution:
    def countCharacters(self, words, chars):
        from collections import Counter
        supply = Counter(chars)
        return sum(len(word) for word in words if not (Counter(word) - supply))
