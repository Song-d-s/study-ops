class Solution:
    def minOperations(self, arr):
        m,r = divmod(sum(arr),len(arr))
        return -1 if r else sum(x-m for x in arr if x>m)
