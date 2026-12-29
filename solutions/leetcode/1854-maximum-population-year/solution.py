class Solution:
    def maximumPopulation(self, logs):
        counts = [0]*102
        for birth, death in logs:
            counts[birth-1950] += 1
            counts[death-1950] -= 1
        from itertools import accumulate
        pop = list(accumulate(counts))
        return 1950 + pop.index(max(pop))
