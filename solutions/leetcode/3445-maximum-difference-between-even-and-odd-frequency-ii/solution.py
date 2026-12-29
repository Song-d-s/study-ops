class Solution:
    def maxDifference(self, s, k):
        chars = set(s)
        ans = -len(s)
        for a in chars:
            for b in chars:
                if a==b:
                    continue
                i = x = y = u = v = 0
                best = [10**9]*4
                for j,c in enumerate(s,1):
                    x += c==a
                    y += c==b
                    while j-i>=k and y-v>=2:
                        key = 2*(u%2)+v%2
                        best[key] = min(best[key],u-v)
                        u += s[i]==a
                        v += s[i]==b
                        i += 1
                    key = 2*(1-x%2)+y%2
                    ans = max(ans,x-y-best[key])
        return ans
