class Solution:
    def deleteNode(self, head, x):
        if x==1:
            return head.next
        cur = head
        for _ in range(x-2):
            cur = cur.next
        cur.next = cur.next.next
        return head
