class Solution:
    def numberOfRounds(self,loginTime,logoutTime):
        def mins(t): return int(t[:2])*60+int(t[3:])
        a,b=mins(loginTime),mins(logoutTime)
        if b<a: b+=1440
        return max(0,b//15-(a+14)//15)
