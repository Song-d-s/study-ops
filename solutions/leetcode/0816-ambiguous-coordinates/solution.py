class Solution:
    def ambiguousCoordinates(self,s):
        def forms(x):
            if len(x)==1 or x[0]!='0': yield x
            if x[-1]=='0': return
            for i in range(1,len(x)):
                if i>1 and x[0]=='0': break
                yield x[:i]+'.'+x[i:]
        s=s[1:-1]
        out=[]
        for i in range(1,len(s)):
            for a in forms(s[:i]):
                for b in forms(s[i:]): out.append(f'({a}, {b})')
        return out
