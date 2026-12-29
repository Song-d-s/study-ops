class Solution:
    def countArrays(self, original, bounds):
        lo = max(l-x for x,(l,r) in zip(original,bounds))
        hi = min(r-x for x,(l,r) in zip(original,bounds))
        return max(0,hi-lo+1)
