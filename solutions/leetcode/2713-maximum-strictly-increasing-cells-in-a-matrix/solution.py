class Solution:
    def maxIncreasingCells(self, mat):
        from collections import defaultdict
        groups = defaultdict(list)
        for i,row in enumerate(mat):
            for j,x in enumerate(row):
                groups[x].append((i,j))
        a,b = [0]*len(mat),[0]*len(mat[0])
        for v in sorted(groups):
            updates = [(i,j,1+max(a[i],b[j])) for i,j in groups[v]]
            for i,j,x in updates:
                a[i] = max(a[i],x)
                b[j] = max(b[j],x)
        return max(a)
