class Solution:
    def deleteNode(self, x):
        x.data = x.next.data
        x.next = x.next.next
