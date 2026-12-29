class Solution:
    def consecutiveSetBits(self, n: int) -> bool:
        # Overlapping pairs each leave one bit in the mask.
        return (n & (n >> 1)).bit_count() == 1
