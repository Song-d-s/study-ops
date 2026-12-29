class Solution:
    def chocolatePickup(self, mat):
        n = len(mat)
        dp = {(0,0):mat[0][0]}
        for t in range(1,2*n-1):
            rows = [i for i in range(max(0,t-n+1),min(t+1,n)) if mat[i][t-i]>=0]
            nxt = {}
            for i in rows:
                for j in rows:
                    v = max(dp.get((i-a,j-b),-1) for a in (0,1) for b in (0,1))
                    if v>=0:
                        nxt[i,j] = v+mat[i][t-i]+(mat[j][t-j] if i!=j else 0)
            dp = nxt
        return max(0,dp.get((n-1,n-1),0))
