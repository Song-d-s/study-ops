class Solution:
    def maxHeightOfTriangle(self, red, blue):
        def height(a,b):
            n = 0
            while a >= n+1:
                n += 1
                a,b = b,a-n
            return n
        return max(height(red,blue),height(blue,red))
