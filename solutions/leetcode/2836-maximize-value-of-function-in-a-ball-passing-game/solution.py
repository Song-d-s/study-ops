class Solution:
    def getMaxFunctionValue(self, receiver, k):
        n = len(receiver)
        pos = list(range(n))
        ans = pos.copy()
        jump = receiver
        sums = receiver
        while k:
            if k&1:
                for i,p in enumerate(pos):
                    ans[i] += sums[p]
                    pos[i] = jump[p]
            k >>= 1
            if k:
                sums = [v+sums[j] for v,j in zip(sums,jump)]
                jump = [jump[j] for j in jump]
        return max(ans)
