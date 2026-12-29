class Solution:
    def maxAbsValExpr(self,arr1,arr2):
        best=0
        for x,y in ((1,1),(1,-1),(-1,1),(-1,-1)):
            a=[x*u+y*v+i for i,(u,v) in enumerate(zip(arr1,arr2))]
            best=max(best,max(a)-min(a))
        return best
