class Solution:
    def smallestPalindrome(self, s, k):
        from math import comb
        from collections import Counter
        freq = Counter(s)
        mid = ''.join(c for c,v in freq.items() if v%2)
        chars = sorted(freq)
        counts = [freq[c]//2 for c in chars]
        total = 0
        ways = 1
        for v in counts:
            total += v
            ways *= comb(total,v)
        if k>ways:
            return ''
        ans = []
        while total:
            for i,c in enumerate(chars):
                if not counts[i]:
                    continue
                w = ways*counts[i]//total
                if w<k:
                    k -= w
                else:
                    ways = w
                    counts[i] -= 1
                    total -= 1
                    ans.append(c)
                    break
        half = ''.join(ans)
        return half+mid+half[::-1]
