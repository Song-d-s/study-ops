class Solution:
    def specialPerm(self, nums):
        from functools import cache
        n = len(nums)
        adj = [[j for j,y in enumerate(nums) if x%y==0 or y%x==0] for x in nums]
        @cache
        def ways(i,mask):
            if not mask:
                return 1
            return sum(ways(j,mask^(1<<j)) for j in adj[i] if mask>>j&1)%1000000007
        full = (1<<n)-1
        return sum(ways(i,full^(1<<i)) for i in range(n))%1000000007
