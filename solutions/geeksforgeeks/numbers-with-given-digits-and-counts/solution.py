class Solution:
    def getSum(self, x, y, z):
        if not hasattr(Solution,'memo'): Solution.memo={}
        memo=Solution.memo
        def calc(i,j,k):
            key=(i,j,k)
            if key in memo: return memo[key]
            count,total=1,0
            for val,a,b,c in ((4,i-1,j,k),(5,i,j-1,k),(6,i,j,k-1)):
                if min(a,b,c)<0: continue
                n,s=calc(a,b,c)
                count+=n
                total+=10*s+val*n
            memo[key]=(count%1000000007,total%1000000007)
            return memo[key]
        return calc(x,y,z)[1]
