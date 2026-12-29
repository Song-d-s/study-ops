class Solution:
    def minMaxDifference(self, num):
        s = str(num)
        first = next((c for c in s if c != '9'), '9')
        return int(s.replace(first,'9')) - int(s.replace(s[0],'0'))
