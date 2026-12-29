class Solution:
    def sumOfEncryptedInt(self, nums):
        return sum(int(max(s)*len(s)) for s in map(str,nums))
