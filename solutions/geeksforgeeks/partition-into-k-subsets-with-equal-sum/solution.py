class Solution:
    def isPartK(self, arr, k):
        target,rem=divmod(sum(arr),k)
        if rem or max(arr)>target: return False
        arr.sort(reverse=True)
        bins=[0]*k
        def fill(i):
            if i==len(arr): return True
            seen=set()
            for j,v in enumerate(bins):
                if v in seen or v+arr[i]>target: continue
                seen.add(v)
                bins[j]+=arr[i]
                if fill(i+1): return True
                bins[j]=v
            return False
        return fill(0)
