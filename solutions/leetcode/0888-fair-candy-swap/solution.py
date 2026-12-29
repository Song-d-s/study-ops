class Solution:
    def fairCandySwap(self, aliceSizes, bobSizes):
        shift = (sum(bobSizes) - sum(aliceSizes)) // 2
        bob = set(bobSizes)
        for x in aliceSizes:
            if x + shift in bob:
                return [x, x + shift]
