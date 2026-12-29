class Solution:
    def maximumGain(self,s,x,y):
        def remove(s,a,b,v):
            out=[]
            score=0
            for c in s:
                if c==b and out and out[-1]==a:
                    out.pop()
                    score+=v
                else: out.append(c)
            return score,out
        if x<y: x,y,s=y,x,s[::-1]
        first,rest=remove(s,'a','b',x)
        return first+remove(rest,'b','a',y)[0]
