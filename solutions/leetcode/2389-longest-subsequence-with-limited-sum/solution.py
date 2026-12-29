class Solution:
    def answerQueries(self, nums, queries):
        from itertools import accumulate
        from bisect import bisect_right
        totals = list(accumulate(sorted(nums)))
        return [bisect_right(totals,q) for q in queries]
