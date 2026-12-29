class Solution:
    def countSeniors(self, details):
        return sum(int(s[11:13])>60 for s in details)
