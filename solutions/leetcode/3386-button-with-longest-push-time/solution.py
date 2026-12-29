class Solution:
    def buttonWithLongestTime(self, events):
        prev = 0
        best = (0,0)
        for button,t in events:
            best = max(best, (t-prev,-button))
            prev = t
        return -best[1]
