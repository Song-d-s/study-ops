class Solution:
    def maxDiff(self,num):
        s=str(num)
        top=bottom=s
        for c in s:
            if c!='9':
                top=s.replace(c,'9')
                break
        if s[0]!='1': bottom=s.replace(s[0],'1')
        else:
            for c in s:
                if c not in '01':
                    bottom=s.replace(c,'0')
                    break
        return int(top)-int(bottom)
