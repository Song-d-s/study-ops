class Solution:
    def rangeSumQueries(self, arr, queries):
        from itertools import accumulate
        p=list(accumulate(arr,initial=0))
        return [p[r+1]-p[l] for l,r in queries]
