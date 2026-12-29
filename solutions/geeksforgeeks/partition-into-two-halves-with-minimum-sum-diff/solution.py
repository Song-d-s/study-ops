class Solution:
    def minDifference(self, arr):
        from itertools import combinations
        from bisect import bisect_left
        m = len(arr)//2
        s = sum(arr)
        ans = abs(s)+sum(map(abs,arr))
        for i in range(m+1):
            a = sorted(map(sum,combinations(arr[:m],i)))
            for b in map(sum,combinations(arr[m:],m-i)):
                j = bisect_left(a,(s+1)//2-b)
                for v in a[max(0,j-1):j+1]:
                    ans = min(ans,abs(s-2*(v+b)))
        return ans
