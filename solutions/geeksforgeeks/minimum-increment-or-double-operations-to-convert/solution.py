class Solution:
    def countMinOperations(self, arr):
        return max(0,max(arr).bit_length()-1)+sum(bin(v).count('1') for v in arr)
