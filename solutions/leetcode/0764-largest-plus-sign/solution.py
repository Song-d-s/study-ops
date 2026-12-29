class Solution:
    def orderOfLargestPlusSign(self,n,mines):
        d=[[n]*n for _ in range(n)]
        for i,j in mines: d[i][j]=0
        for i in range(n):
            a=b=c=e=0
            for j in range(n):
                k=n-1-j
                a=a+1 if d[i][j] else 0
                b=b+1 if d[i][k] else 0
                c=c+1 if d[j][i] else 0
                e=e+1 if d[k][i] else 0
                d[i][j]=min(d[i][j],a)
                d[i][k]=min(d[i][k],b)
                d[j][i]=min(d[j][i],c)
                d[k][i]=min(d[k][i],e)
        return max(map(max,d))
