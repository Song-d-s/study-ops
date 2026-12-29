class Solution:
    def minParentheses(self, s):
        need=balance=0
        for x in s:
            if x=='(': balance+=1
            elif balance: balance-=1
            else: need+=1
        return need+balance
