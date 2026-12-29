class Solution:
    def digitCount(self, num):
        return all(num.count(str(i)) == int(x) for i,x in enumerate(num))
