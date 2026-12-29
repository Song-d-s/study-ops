class Solution:
    def findPeakGrid(self, mat):
        lo,hi=0,len(mat)-1
        while lo<=hi:
            i=(lo+hi)//2
            row=mat[i]
            j=row.index(max(row))
            if i and mat[i-1][j]>row[j]: hi=i-1
            elif i+1<len(mat) and mat[i+1][j]>row[j]: lo=i+1
            else: return [i,j]
