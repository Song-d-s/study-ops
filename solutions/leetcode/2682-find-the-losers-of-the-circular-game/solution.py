class Solution:
    def circularGameLosers(self, n, k):
        seen = set()
        pos = 0
        while pos not in seen:
            seen.add(pos)
            pos = (pos + len(seen)*k) % n
        return [i+1 for i in range(n) if i not in seen]
