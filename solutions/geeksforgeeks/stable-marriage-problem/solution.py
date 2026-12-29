class Solution:
    def stableMarriage(self, men, women):
        n=len(men)
        ranks=[[0]*n for _ in men]
        for i,row in enumerate(women):
            for j,m in enumerate(row): ranks[i][m]=j
        idx=[0]*n
        partner=[-1]*n
        for m in range(n):
            while m!=-1:
                w=men[m][idx[m]]
                idx[m]+=1
                old=partner[w]
                if old==-1 or ranks[w][m]<ranks[w][old]:
                    partner[w]=m
                    m=old
        ans=[0]*n
        for w,m in enumerate(partner): ans[m]=w
        return ans
