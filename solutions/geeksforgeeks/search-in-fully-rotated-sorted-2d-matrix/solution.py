class Solution:
    def searchMatrix(self, mat, x):
        m=len(mat[0])
        def val(i): return mat[i//m][i%m]
        l,r=0,len(mat)*m-1
        while l<=r:
            mid=(l+r)//2
            v=val(mid)
            if v==x: return True
            if val(l)<=v:
                if val(l)<=x<v: r=mid-1
                else: l=mid+1
            elif v<x<=val(r): l=mid+1
            else: r=mid-1
        return False
