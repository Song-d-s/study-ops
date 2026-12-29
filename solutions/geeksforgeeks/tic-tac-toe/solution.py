class Solution:
    def isValid(self, board):
        b = ''.join(board).replace(' ','')
        lines = [b[i:i+3] for i in (0,3,6)] + [b[i::3] for i in range(3)] + [b[::4],b[2:7:2]]
        return b.count('X')==5 and sum(len(set(line))==1 for line in lines)<=1
