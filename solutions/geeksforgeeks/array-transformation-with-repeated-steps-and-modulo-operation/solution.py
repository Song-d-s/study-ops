class Solution:
    def arrayTransform(self, arr, k):
        counts = [0]*81
        for x in arr:
            counts[x] += 1
        for _ in range(k):
            extra = counts[-1]
            counts = [extra] + counts[:-1]
            counts[1] += extra
        return sum(counts)
