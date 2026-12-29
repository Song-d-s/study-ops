class Solution:
    def colSum(self, mat):
        return list(map(sum, zip(*mat)))
