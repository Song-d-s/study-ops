class Solution:
    def minimumMoney(self, transactions):
        loss = sum(max(0,a-b) for a,b in transactions)
        return loss+max(min(a,b) for a,b in transactions)
