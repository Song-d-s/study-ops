class Solution:
    def minimizeConcatenatedLength(self, words):
        first = words[0]
        dp = {(first[0],first[-1]):len(first)}
        for w in words[1:]:
            a,b = w[0],w[-1]
            nxt = {}
            for (l,r),size in dp.items():
                size += len(w)
                nxt[l,b] = min(nxt.get((l,b),10**9),size-(r==a))
                nxt[a,r] = min(nxt.get((a,r),10**9),size-(b==l))
            dp = nxt
        return min(dp.values())
