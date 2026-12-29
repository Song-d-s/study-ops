class Solution:
    def slowestKey(self, releaseTimes, keysPressed):
        return max((end-start,key) for start,end,key in zip([0]+releaseTimes,releaseTimes,keysPressed))[1]
