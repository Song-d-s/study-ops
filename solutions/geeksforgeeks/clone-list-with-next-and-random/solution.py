class Solution:
    def cloneLinkedList(self, head):
        copies={None:None}
        node=head
        while node:
            copies[node]=Node(node.data)
            node=node.next
        node=head
        while node:
            copies[node].next=copies[node.next]
            copies[node].random=copies[node.random]
            node=node.next
        return copies[head]
