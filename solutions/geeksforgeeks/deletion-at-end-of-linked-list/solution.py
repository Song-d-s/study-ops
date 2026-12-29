class Solution:
    def removeLastNode(self, head):
        if not head or not head.next: return None
        cur=head
        while cur.next.next: cur=cur.next
        cur.next=None
        return head
