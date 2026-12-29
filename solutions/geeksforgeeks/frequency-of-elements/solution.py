class Solution:
    def countFreq(self, arr):
        from collections import Counter
        return [[v,n] for v,n in Counter(arr).items()]
