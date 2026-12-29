class Solution:
    def maxValue(self,n,x):
        neg=n[0]=='-'
        for i in range(int(neg),len(n)):
            if (neg and int(n[i])>x) or (not neg and int(n[i])<x):
                return n[:i]+str(x)+n[i:]
        return n+str(x)
