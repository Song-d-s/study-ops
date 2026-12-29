class Solution:
    def rightmostNonZeroDigit(self, arr):
        d = 0
        p = 1
        for x in arr:
            if not x: return -1
            while x%2==0: x//=2; d+=1
            while x%5==0: x//=5; d-=1
            p = p*x%10
        return 5 if d<0 else p*pow(2,d,10)%10
