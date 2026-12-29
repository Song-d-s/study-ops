class Solution:
    def subarrayXor(self, arr, m):
        freq = {0:1}
        ans = prefix = 0
        for x in arr:
            prefix ^= x
            ans += freq.get(prefix^m,0)
            freq[prefix] = freq.get(prefix,0)+1
        return ans
