class Solution:
    def sortString(self, s):
        from collections import Counter
        freq = Counter(s)
        letters = sorted(freq)
        out = []
        while len(out) < len(s):
            for c in letters:
                if freq[c]:
                    freq[c] -= 1
                    out.append(c)
            letters.reverse()
        return ''.join(out)
