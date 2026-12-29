class Solution:
    def majorityFrequencyGroup(self, s):
        from collections import Counter
        counts = Counter(s)
        groups = Counter(counts.values())
        best = max(groups,key=lambda f:(groups[f],f))
        return ''.join(ch for ch,c in counts.items() if c==best)
