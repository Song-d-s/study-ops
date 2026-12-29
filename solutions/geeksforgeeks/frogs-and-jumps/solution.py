class Solution:
    def unvisitedLeaves(self, arr, k):
        seen = bytearray(k+1)
        for s in sorted(set(arr)):
            if 0<s<=k and not seen[s]: seen[s::s] = bytes([1])*(k//s)
        return k-sum(seen)
