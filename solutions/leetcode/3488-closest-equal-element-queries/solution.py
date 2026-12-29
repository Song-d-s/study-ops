class Solution:
    def solveQueries(self, nums, queries):
        from collections import defaultdict
        pos = defaultdict(list)
        n = len(nums)
        for i,x in enumerate(nums):
            pos[x].append(i)
        ans = [-1]*n
        for p in pos.values():
            if len(p)>1:
                for i,x in enumerate(p):
                    ans[x] = min((x-p[i-1])%n,(p[(i+1)%len(p)]-x)%n)
        return [ans[i] for i in queries]
