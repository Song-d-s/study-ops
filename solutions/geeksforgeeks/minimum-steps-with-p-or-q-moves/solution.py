class Solution:
    def moves(self, n, p, q):
        p,q = sorted((p,q))
        for b in range(n//q,-1,-1):
            rem = n-b*q
            if rem%p==0:
                return b+rem//p
        return -1
