class Solution:
    def countgroup(self, arr):
        v = 0
        for x in arr: v ^= x
        return 0 if v else pow(2,len(arr)-1,1000000007)-1
