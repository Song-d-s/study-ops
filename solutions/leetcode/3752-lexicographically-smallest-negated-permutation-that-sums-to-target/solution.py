class Solution:
    def lexSmallestNegatedPerm(self, n, target):
        total = n*(n+1)//2
        if abs(target)>total or (total-target)%2:
            return []
        need = (total-target)//2
        neg,pos = [],[]
        for i in range(n,0,-1):
            if need>=i:
                neg.append(-i)
                need -= i
            else:
                pos.append(i)
        return neg+pos[::-1]
