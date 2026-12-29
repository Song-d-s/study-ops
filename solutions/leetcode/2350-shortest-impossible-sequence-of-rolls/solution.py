class Solution:
    def shortestSequence(self, rolls, k):
        seen = set()
        ans = 1
        for x in rolls:
            seen.add(x)
            if len(seen)==k:
                ans += 1
                seen.clear()
        return ans
