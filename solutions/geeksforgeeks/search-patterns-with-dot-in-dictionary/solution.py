class Solution:
    def countMatches(self, d, words):
        from collections import defaultdict
        index = defaultdict(int)
        sizes = defaultdict(int)
        for i,w in enumerate(d):
            bit = 1 << i
            sizes[len(w)] |= bit
            for j,c in enumerate(w):
                index[j,c] |= bit
        ans = 0
        for w in words:
            matches = sizes[len(w)]
            for j,c in enumerate(w):
                if c != '.':
                    matches &= index[j,c]
            ans += bool(matches)
        return ans
