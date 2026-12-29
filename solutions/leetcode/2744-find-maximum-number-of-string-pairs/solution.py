class Solution:
    def maximumNumberOfStringPairs(self, words):
        seen = set()
        pairs = 0
        for word in words:
            pairs += word[::-1] in seen
            seen.add(word)
        return pairs
