class Solution:
    def minCostGoodCaption(self, caption):
        n = len(caption)
        if n<3:
            return ''
        a = [ord(c)-97 for c in caption]
        dp = [10**9]*(n+1)
        dp[n] = 0
        for i in range(n-3,-1,-1):
            for j in range(i+3,min(i+5,n)+1):
                v = sorted(a[i:j])
                mid = v[len(v)//2]
                dp[i] = min(dp[i],dp[j]+sum(abs(x-mid) for x in v))
        out = []
        states = {0}
        for i in range(n):
            opts = []
            for state in states:
                if state==0:
                    for j in range(i+3,min(i+5,n)+1):
                        v = sorted(a[i:j])
                        mid = v[(len(v)-1)//2]
                        if dp[i]==dp[j]+sum(abs(x-mid) for x in v):
                            opts.append((mid,(mid,j)))
                else:
                    c,j = state
                    opts.append((c,0 if j==i+1 else state))
            best = min(x for x,_ in opts)
            states = {s for x,s in opts if x==best}
            out.append(chr(97+best))
        return ''.join(out)
