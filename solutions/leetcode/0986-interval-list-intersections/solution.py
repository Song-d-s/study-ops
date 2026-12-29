class Solution:
    def intervalIntersection(self,firstList,secondList):
        i=j=0
        out=[]
        while i<len(firstList) and j<len(secondList):
            a,b=firstList[i]
            c,d=secondList[j]
            if max(a,c)<=min(b,d): out.append([max(a,c),min(b,d)])
            if b<d: i+=1
            else: j+=1
        return out
