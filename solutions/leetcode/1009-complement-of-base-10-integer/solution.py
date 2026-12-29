class Solution:
    def bitwiseComplement(self, n):
        return ((1 << max(1, n.bit_length())) - 1) ^ n
