class Solution:
    def alphabetBoardPath(self,target):
        r=c=0
        out=[]
        for ch in target:
            i,j=divmod(ord(ch)-97,5)
            out.append('U'*(r-i)+'L'*(c-j)+'R'*(j-c)+'D'*(i-r)+'!')
            r,c=i,j
        return ''.join(out)
