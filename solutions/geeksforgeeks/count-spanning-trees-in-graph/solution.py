class Solution:
    def countSpanTree(self, V, edges):
        if V==1: return 1
        a = [[0]*V for _ in range(V)]
        for u,v in edges:
            a[u][u]+=1
            a[v][v]+=1
            a[u][v]-=1
            a[v][u]-=1
        prev = 1
        for k in range(V-2):
            for i in range(k+1,V-1):
                for j in range(k+1,V-1):
                    a[i][j]=(a[i][j]*a[k][k]-a[i][k]*a[k][j])//prev
            prev=a[k][k]
        return a[V-2][V-2]
