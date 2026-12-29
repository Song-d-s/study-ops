class Solution:
    def angleClock(self,hour,minutes):
        d=abs(30*(hour%12)-5.5*minutes)
        return min(d,360-d)
