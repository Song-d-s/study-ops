class Solution:
    def findSize(self, head):
        n=0
        while head:
            head=head.next
            n+=1
        return n
