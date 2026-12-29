class Solution:
    def minSwaps(self,s):
        n=len(s)
        ones=s.count('1')
        if abs(n-2*ones)>1: return -1
        best=n
        for start in (0,1):
            if (n+start)//2!=ones: continue
            bad=sum(int(c)!=(i+start)%2 for i,c in enumerate(s))
            best=min(best,bad//2)
        return best
