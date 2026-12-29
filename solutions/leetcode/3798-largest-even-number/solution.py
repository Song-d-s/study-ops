class Solution:
    def largestEven(self, s):
        return s[:s.rfind('2')+1]
