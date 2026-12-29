class Solution:
    def maximizeSquareArea(self, m, n, hFences, vFences):
        def gaps(fences,end):
            a = sorted(fences+[1,end])
            return {b-x for i,x in enumerate(a) for b in a[i+1:]}
        side = max(gaps(hFences,m)&gaps(vFences,n),default=0)
        return side**2%1000000007 if side else -1
