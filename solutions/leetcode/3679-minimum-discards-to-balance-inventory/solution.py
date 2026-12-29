class Solution:
    def minArrivalsToDiscard(self, arrivals, w, m):
        from collections import Counter
        freq = Counter()
        ans = 0
        for i,x in enumerate(arrivals):
            if i>=w and arrivals[i-w] is not None:
                freq[arrivals[i-w]] -= 1
            if freq[x]>=m:
                arrivals[i] = None
                ans += 1
            else:
                freq[x] += 1
        return ans
