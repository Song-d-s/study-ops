class Solution:
    def countOccurrences(self, mat, x):
        m=len(mat[0])
        def lower(k):
            l,r=0,len(mat)*m
            while l<r:
                mid=(l+r)//2
                if mat[mid//m][mid%m]<k: l=mid+1
                else: r=mid
            return l
        return lower(x+1)-lower(x)
