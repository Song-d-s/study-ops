class Solution:
    def constructDistancedSequence(self,n):
        a=[0]*(2*n-1)
        def visit(i,mask):
            while i<len(a) and a[i]: i+=1
            if i==len(a): return True
            for k in range(n,0,-1):
                if mask>>k&1: continue
                j=i if k==1 else i+k
                if j>=len(a) or a[j]: continue
                a[i]=a[j]=k
                if visit(i+1,mask|(1<<k)): return True
                a[i]=a[j]=0
            return False
        visit(0,0)
        return a
