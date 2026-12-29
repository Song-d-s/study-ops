class Solution:
    def residuePrefixes(self, s):
        seen = set()
        count = 0
        for i,ch in enumerate(s,1):
            seen.add(ch)
            if len(seen) > 2:
                break
            count += len(seen) == i%3
        return count
