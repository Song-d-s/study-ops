class Solution:
    def minSwaps(self, s1, s2):
        a=b=0
        for x,y in zip(s1,s2):
            if x<y: a+=1
            elif x>y: b+=1
        if (a+b)%2: return -1
        return (a+b)//2+a%2
