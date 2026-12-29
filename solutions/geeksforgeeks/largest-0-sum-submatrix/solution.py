class Solution:
    def zeroSumSubmat(self, mat):
        if len(mat)>len(mat[0]): mat = list(zip(*mat))
        ans = 0
        for i in range(len(mat)):
            a = [0]*len(mat[0])
            for j in range(i,len(mat)):
                first = {0:-1}
                s = 0
                for k,x in enumerate(mat[j]):
                    a[k] += x
                    s += a[k]
                    ans = max(ans,(j-i+1)*(k-first.setdefault(s,k)))
        return ans
