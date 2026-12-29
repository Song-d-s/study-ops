class Solution:
    def kthLargest(self, arr, k):
        from itertools import accumulate
        p = list(accumulate(arr,initial=0))
        s = [p[j]-p[i] for j in range(1,len(p)) for i in range(j)]
        s.sort()
        return s[-k]
