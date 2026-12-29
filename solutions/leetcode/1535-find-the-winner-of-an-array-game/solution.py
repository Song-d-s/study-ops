class Solution:
    def getWinner(self,arr,k):
        best=arr[0]
        run=0
        for x in arr[1:]:
            if x>best: best,run=x,0
            run+=1
            if run>=k: break
        return best
