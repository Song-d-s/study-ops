class Solution:
    def insertPos(self, head, pos, val):
        node=Node(val)
        if pos==1:
            node.next=head
            return node
        cur=head
        for _ in range(pos-2): cur=cur.next
        node.next=cur.next
        cur.next=node
        return head
