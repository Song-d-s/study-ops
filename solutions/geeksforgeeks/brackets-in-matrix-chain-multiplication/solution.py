class Solution:
    def matrixChainOrder(self, arr):
        from functools import lru_cache
        @lru_cache(None)
        def solve(i,j):
            if i+1==j: return 0,chr(65+i)
            best = (float('inf'),'')
            for k in range(i+1,j):
                a,x = solve(i,k)
                b,y = solve(k,j)
                best = min(best,(a+b+arr[i]*arr[k]*arr[j],'('+x+y+')'))
            return best
        return solve(0,len(arr)-1)[1]
