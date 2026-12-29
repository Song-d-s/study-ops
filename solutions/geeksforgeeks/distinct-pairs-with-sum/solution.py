class Solution:
    def distinctPairs(self, arr, target):
        from collections import Counter
        freq = Counter(arr)
        return [[x,target-x] for x in sorted(freq) if (2*x<target and target-x in freq) or (2*x==target and freq[x]>1)]
