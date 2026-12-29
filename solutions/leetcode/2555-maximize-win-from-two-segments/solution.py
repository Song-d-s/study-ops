class Solution:
    def maximizeWin(self, prizePositions, k):
        best = [0]
        left = ans = 0
        for right,x in enumerate(prizePositions):
            while x-prizePositions[left]>k:
                left += 1
            size = right-left+1
            ans = max(ans,size+best[left])
            best.append(max(best[-1],size))
        return ans
