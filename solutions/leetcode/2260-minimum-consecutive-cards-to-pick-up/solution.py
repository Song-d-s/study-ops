class Solution:
    def minimumCardPickup(self, cards):
        last = {}
        best = len(cards)+1
        for i,v in enumerate(cards):
            if v in last:
                best = min(best,i-last[v]+1)
            last[v] = i
        return -1 if best>len(cards) else best
