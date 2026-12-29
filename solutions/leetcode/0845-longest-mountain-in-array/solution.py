class Solution:
    def longestMountain(self,arr):
        up=down=best=0
        for a,b in zip(arr,arr[1:]):
            if a==b or (a<b and down): up=down=0
            if a<b: up+=1
            if a>b: down+=1
            if up and down: best=max(best,up+down+1)
        return best
