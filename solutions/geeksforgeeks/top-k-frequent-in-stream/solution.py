class Solution:
    def kTop(self, k, arr):
        from bisect import insort
        f = {}
        top = []
        ans = []
        for x in arr:
            n = f.get(x,0)
            if (-n,x) in top: top.remove((-n,x))
            f[x] = n+1
            insort(top,(-n-1,x))
            if len(top)>k: top.pop()
            ans.append([v for _,v in top])
        return ans
