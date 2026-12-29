class Solution:
    def luckyPermutations(self, arr, graph):
        from functools import lru_cache
        n=len(arr)
        adj=[0]*(n+1)
        for x,y in graph:
            adj[x]|=1<<y
            adj[y]|=1<<x
        allowed=[sum(1<<i for i,y in enumerate(arr) if adj[x]>>y&1) for x in range(n+1)]
        allowed[0]=(1<<n)-1
        @lru_cache(None)
        def ways(mask,last):
            if not mask: return 1
            options=mask&allowed[last]
            ans=0
            while options:
                bit=options&-options
                ans+=ways(mask^bit,arr[bit.bit_length()-1])
                options^=bit
            return ans
        return ways(allowed[0],0)
