class Solution:
    def findSubarray(self, arr):
        best = -1
        size = start = l = total = 0
        for i,x in enumerate(arr):
            if x<0:
                l,total = i+1,0
                continue
            total += x
            if (total,i-l+1)>(best,size): best,size,start = total,i-l+1,l
        return arr[start:start+size] if size else [-1]
