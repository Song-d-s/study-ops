class Solution:
    def numSub(self,s):
        return sum(len(x)*(len(x)+1)//2 for x in s.split('0'))%1000000007
