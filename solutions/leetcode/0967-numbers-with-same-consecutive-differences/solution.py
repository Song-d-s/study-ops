class Solution:
    def numsSameConsecDiff(self,n,k):
        out=list(range(1,10))
        for _ in range(n-1):
            nxt=[]
            for x in out:
                for y in {x%10+k,x%10-k}:
                    if 0<=y<10: nxt.append(10*x+y)
            out=nxt
        return out
