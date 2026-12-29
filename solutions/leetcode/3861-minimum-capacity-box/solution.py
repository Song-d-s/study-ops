class Solution:
    def minimumIndex(self, capacity, itemSize):
        best = -1
        for i,size in enumerate(capacity):
            if size >= itemSize and (best == -1 or size < capacity[best]):
                best = i
        return best
