class Solution:
    def queryResults(self, limit, queries):
        from collections import Counter
        freq = Counter()
        colors = {}
        ans = []
        for x,c in queries:
            if x in colors:
                old = colors[x]
                freq[old] -= 1
                if not freq[old]:
                    del freq[old]
            colors[x] = c
            freq[c] += 1
            ans.append(len(freq))
        return ans
