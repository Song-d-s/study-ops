class Solution:
    def reverse(self, head):
        last = None
        while head:
            head.next,head.prev = head.prev,head.next
            last = head
            head = head.prev
        return last
