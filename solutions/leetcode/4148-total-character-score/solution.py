class Solution:
    def calculateScore(self, word: str, chars: str, limits: list[int]) -> int:
        from collections import Counter

        freq = Counter(word)
        return sum(min(freq[ch], limit) for ch, limit in zip(chars, limits))
