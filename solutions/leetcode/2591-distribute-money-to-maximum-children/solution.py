class Solution:
    def distMoney(self, money, children):
        if money < children:
            return -1
        extra = money - children
        count = min(children, extra//7)
        left = extra - count*7
        if count == children and left:
            return count-1
        if count == children-1 and left == 3:
            return count-1
        return count
