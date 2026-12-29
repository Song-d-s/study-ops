class Solution:
    def numberOfChild(self, n, k):
        cycle = 2*(n-1)
        t = k%cycle
        return min(t,cycle-t)
