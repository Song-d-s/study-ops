class Solution:
    def maxMinHeight(self, arr, k, w):
        n = len(arr)
        lo = min(arr)
        hi = lo+k
        while lo<hi:
            m = (lo+hi+1)//2
            ends = [0]*(n+w)
            used = active = 0
            for i,x in enumerate(arr):
                active -= ends[i]
                need = m-x-active
                if need>0:
                    used += need
                    if used>k: break
                    active += need
                    ends[i+w] = need
            if used>k: hi=m-1
            else: lo=m
        return lo
