class Solution:
    def countPairs(self, arr, target):
        freq = {}
        total = 0
        for x in arr:
            total += freq.get(target-x,0)
            freq[x] = freq.get(x,0)+1
        return total
