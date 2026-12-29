class Solution:
    def longIncPath(self, mat):
        m = len(mat[0])+2
        a = [-1]*m
        for row in mat: a.extend([-1]+row+[-1])
        a.extend([-1]*m)
        deg = bytearray(len(a))
        steps = (-1,1,m,-m)
        q = []
        for i,x in enumerate(a):
            if x<0: continue
            deg[i] = sum(a[i+d]>x for d in steps)
            if not deg[i]: q.append(i)
        ans = 0
        while q:
            ans += 1
            nxt = []
            for i in q:
                for d in steps:
                    j = i+d
                    if 0<=a[j]<a[i]:
                        deg[j]-=1
                        if not deg[j]: nxt.append(j)
            q = nxt
        return ans
