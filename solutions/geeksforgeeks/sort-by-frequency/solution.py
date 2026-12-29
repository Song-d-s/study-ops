class Solution:
    def frequencySort(self, s):
        from collections import Counter
        f=Counter(s)
        return ''.join(c*f[c] for c in sorted(f,key=lambda c:(f[c],c)))
