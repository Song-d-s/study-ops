class Solution:
    def insertNodeAtPos(self, head, pos, x):
        node=Node(x)
        cur=head
        if pos==0:
            while cur.next is not head: cur=cur.next
        else:
            for _ in range(pos-1): cur=cur.next
        node.next=cur.next
        cur.next=node
        return node if pos==0 else head
