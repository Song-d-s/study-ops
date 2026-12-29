class Solution:
    def maximumBinaryString(self,binary):
        zeros=binary.count('0')
        if zeros<2: return binary
        i=binary.index('0')+zeros-1
        return '1'*i+'0'+'1'*(len(binary)-i-1)
