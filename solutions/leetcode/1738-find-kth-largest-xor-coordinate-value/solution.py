class Solution:
    def kthLargestValue(self,matrix,k):
        d=[0]*len(matrix[0])
        values=[]
        for row in matrix:
            s=0
            for i,x in enumerate(row):
                s^=x
                d[i]^=s
                values.append(d[i])
        values.sort()
        return values[-k]
