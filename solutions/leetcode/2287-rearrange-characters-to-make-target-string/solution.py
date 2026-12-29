class Solution:
    def rearrangeCharacters(self, s, target):
        from collections import Counter
        counts = Counter(s)
        return min(counts[ch]//n for ch,n in Counter(target).items())
