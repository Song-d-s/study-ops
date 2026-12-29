class Solution:
    def maxChunksToSorted(self,arr):
        high=-1
        count=0
        for i,x in enumerate(arr):
            high=max(high,x)
            count+=high==i
        return count
