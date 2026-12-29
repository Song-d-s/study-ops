class Solution:
    def freqInRange(self, arr, queries):
        from collections import defaultdict
        from bisect import bisect_left, bisect_right
        idx = defaultdict(list)
        for i,x in enumerate(arr):
            idx[x].append(i)
        return [bisect_right(idx[x],r)-bisect_left(idx[x],l) for l,r,x in queries]
