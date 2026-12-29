class Solution:
    def findAndReplacePattern(self,words,pattern):
        def shape(s):
            d={}
            return [d.setdefault(c,len(d)) for c in s]
        expected=shape(pattern)
        return [w for w in words if shape(w)==expected]
