class Solution:
    def maxSubstringLength(self, s, k):
        first = {x:s.index(x) for x in set(s)}
        last = {x:s.rindex(x) for x in first}
        intervals = []
        for x,l in first.items():
            r = last[x]
            i = l
            while i<=r:
                if first[s[i]]<l:
                    break
                r = max(r,last[s[i]])
                i += 1
            else:
                if r-l+1<len(s):
                    intervals.append((r,l))
        end = -1
        for r,l in sorted(intervals):
            if l>end:
                k -= 1
                end = r
        return k<=0
