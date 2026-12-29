class Solution:
    def twoSum(self, arr, target):
        i,j = 0,len(arr)-1
        while i < j:
            s = arr[i]+arr[j]
            if s == target:
                return [i+1,j+1]
            if s < target:
                i += 1
            else:
                j -= 1
        return [-1,-1]
