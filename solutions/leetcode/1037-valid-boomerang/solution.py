class Solution:
    def isBoomerang(self, points):
        (a,b), (c,d), (e,f) = points
        return (c-a)*(f-b) != (e-a)*(d-b)
