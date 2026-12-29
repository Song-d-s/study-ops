class Solution:
    def largestVariance(self, s):
        from collections import Counter
        freq = Counter(s)
        best = 0
        for a in freq:
            for b in freq:
                if a==b or freq[a]<=best:
                    continue
                x = y = 0
                left = freq[b]
                for c in s:
                    if c==a:
                        x += 1
                    elif c==b:
                        y += 1
                        left -= 1
                    else:
                        continue
                    if y:
                        best = max(best,x-y)
                    if x<y and left:
                        x = y = 0
        return best
