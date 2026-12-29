class Solution:
    def countComponents(self, nums, threshold):
        p = list(range(threshold+1))
        def find(x):
            while p[x]!=x:
                p[x] = p[p[x]]
                x = p[x]
            return x
        for v in nums:
            if v<=threshold:
                r = find(v)
                for j in range(v*2,threshold+1,v):
                    p[find(j)] = r
        large = sum(x>threshold for x in nums)
        return large+len({find(x) for x in nums if x<=threshold})
