class Solution:
    def lexGreaterPermutation(self, s, target):
        from collections import Counter
        freq = Counter(s)
        i = 0
        while i<len(s) and freq[target[i]]:
            freq[target[i]] -= 1
            i += 1
        while i>=0:
            if i<len(s):
                for c in sorted(freq):
                    if c>target[i] and freq[c]:
                        freq[c] -= 1
                        return target[:i]+c+''.join(sorted(freq.elements()))
            i -= 1
            if i>=0:
                freq[target[i]] += 1
        return ''
