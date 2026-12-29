class Solution:
    def diStringMatch(self, s):
        lo, hi = 0, len(s)
        result = []
        for ch in s:
            if ch == 'I':
                result.append(lo)
                lo += 1
            else:
                result.append(hi)
                hi -= 1
        return result + [lo]
