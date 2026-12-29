class Solution:
    def findString(self, n, k):
        out=['0']*n
        seen={0}
        mod=k**(n-1)
        v=0
        while len(seen)<k**n:
            for digit in range(k-1,-1,-1):
                w=v*k+digit
                if w not in seen:
                    seen.add(w)
                    out.append(str(digit))
                    v=w%mod
                    break
            else: break
        return ''.join(out)
