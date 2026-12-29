class Solution:
    def maxPartitionsAfterOperations(self, s, k):
        if k==26:
            return 1
        dp = {0:0}
        mask = cuts = 0
        for c in s:
            bit = 1<<(ord(c)-97)
            nxt = {}
            for m,v in dp.items():
                x = m|bit
                if x.bit_count()>k:
                    x,v = bit,v+1
                nxt[x] = max(nxt.get(x,0),v)
            for i in range(26):
                x = mask|1<<i
                v = cuts
                if x.bit_count()>k:
                    x,v = 1<<i,v+1
                nxt[x] = max(nxt.get(x,0),v)
            mask |= bit
            if mask.bit_count()>k:
                mask = bit
                cuts += 1
            dp = nxt
        return max(dp.values())+1
