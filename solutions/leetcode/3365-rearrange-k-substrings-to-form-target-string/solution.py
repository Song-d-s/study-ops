class Solution:
    def isPossibleToRearrange(self, s, t, k):
        from collections import Counter
        n = len(s)//k
        def chunks(x):
            return Counter(x[i:i+n] for i in range(0,len(x),n))
        return chunks(s)==chunks(t)
