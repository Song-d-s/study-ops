class Solution:
    def multiplyTwoLists(self, first, second):
        mod=1000000007
        def number(node):
            v=0
            while node:
                v=(10*v+node.data)%mod
                node=node.next
            return v
        return number(first)*number(second)%mod
