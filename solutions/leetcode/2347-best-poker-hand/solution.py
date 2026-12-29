class Solution:
    def bestHand(self, ranks, suits):
        from collections import Counter
        if len(set(suits)) == 1:
            return 'Flush'
        times = max(Counter(ranks).values())
        if times >= 3:
            return 'Three of a Kind'
        return 'Pair' if times == 2 else 'High Card'
