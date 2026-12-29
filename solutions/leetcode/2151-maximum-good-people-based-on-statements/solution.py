class Solution:
    def maximumGood(self, statements):
        n = len(statements)
        good = [sum(1<<j for j,x in enumerate(row) if x==1) for row in statements]
        bad = [sum(1<<j for j,x in enumerate(row) if x==0) for row in statements]
        best = 0
        for mask in range(1<<n):
            if mask.bit_count()<=best:
                continue
            for i in range(n):
                if mask>>i&1 and (good[i]&~mask or bad[i]&mask):
                    break
            else:
                best = mask.bit_count()
        return best
