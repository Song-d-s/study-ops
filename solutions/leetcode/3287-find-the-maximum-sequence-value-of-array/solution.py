class Solution:
    def maxValue(self, nums, k):
        def build(a):
            d = [set() for _ in range(k+1)]
            d[0].add(0)
            out = []
            for i,x in enumerate(a):
                for j in range(min(i+1,k),0,-1):
                    d[j].update(v|x for v in d[j-1])
                out.append(d[k].copy())
            return out
        l,r = build(nums),build(nums[::-1])[::-1]
        best = 0
        for i in range(k-1,len(nums)-k):
            for x in l[i]:
                for y in r[i+1]:
                    best = max(best,x^y)
        return best
