class Solution:
    def isReachableAtTime(self, sx, sy, fx, fy, t):
        d = max(abs(fx-sx),abs(fy-sy))
        return d<=t and not (d==0 and t==1)
