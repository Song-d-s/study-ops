class Solution:
    def isRobotBounded(self,instructions):
        x=y=0
        a,b=0,1
        for c in instructions:
            if c=='G':
                x+=a
                y+=b
            elif c=='L': a,b=-b,a
            else: a,b=b,-a
        return (x,y)==(0,0) or (a,b)!=(0,1)
