class Solution:
    def maxProduct(self, s):
        n = len(s)
        full = (1<<n)-1
        best = [0]*(full+1)
        for mask in range(1,full+1):
            part = ''.join(s[i] for i in range(n) if mask>>i & 1)
            if part == part[::-1]:
                best[mask] = len(part)
            else:
                best[mask] = max(best[mask^(1<<i)] for i in range(n) if mask>>i & 1)
        return max(best[m]*best[full^m] for m in range(full+1))
