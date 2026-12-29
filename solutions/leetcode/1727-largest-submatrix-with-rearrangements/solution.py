class Solution:
    def largestSubmatrix(self,matrix):
        h=[0]*len(matrix[0])
        ans=0
        for row in matrix:
            h=[v+1 if x else 0 for v,x in zip(h,row)]
            for i,v in enumerate(sorted(h,reverse=True),1):
                ans=max(ans,i*v)
        return ans
