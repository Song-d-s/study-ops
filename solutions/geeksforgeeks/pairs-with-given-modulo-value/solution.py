class Solution:
    def countPairs(self, arr, k):
        f = bytearray(max(arr)+1)
        for x in arr: f[x]=1
        return sum(f[k if k else 2*d::d].count(1) for d in arr if d>k)
