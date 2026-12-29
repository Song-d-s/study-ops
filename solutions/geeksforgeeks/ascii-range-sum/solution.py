class Solution:
    def asciirange(self, s):
        start={}
        end={}
        total=0
        for c in s:
            end[c]=total
            total+=ord(c)
            start.setdefault(c,total)
        return [end[c]-v for c,v in start.items() if end[c]>v]
