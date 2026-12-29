class Solution:
    def generateMatrix(self, rowSum, colSum):
        a = [[0]*len(colSum) for _ in rowSum]
        i = j = 0
        while i<len(rowSum) and j<len(colSum):
            x = min(rowSum[i],colSum[j])
            a[i][j] = x
            rowSum[i] -= x
            colSum[j] -= x
            if not rowSum[i]:
                i += 1
            else:
                j += 1
        return a
