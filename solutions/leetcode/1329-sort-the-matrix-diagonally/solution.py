class Solution:
    def diagonalSort(self,mat):
        from collections import defaultdict
        d=defaultdict(list)
        for i,row in enumerate(mat):
            for j,x in enumerate(row): d[i-j].append(x)
        for a in d.values(): a.sort(reverse=True)
        for i,row in enumerate(mat):
            for j in range(len(row)): row[j]=d[i-j].pop()
        return mat
