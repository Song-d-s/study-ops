class Solution:
    def maximumBags(self, capacity, rocks, additionalRocks):
        count = 0
        for diff in sorted(c-r for c,r in zip(capacity,rocks)):
            if diff>additionalRocks:
                break
            additionalRocks -= diff
            count += 1
        return count
