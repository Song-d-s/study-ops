class Solution:
    def minimumPartition(self, s, k):
        parts = 1
        value = 0
        for c in s:
            d = int(c)
            if d>k:
                return -1
            value = value*10+d
            if value>k:
                parts += 1
                value = d
        return parts
