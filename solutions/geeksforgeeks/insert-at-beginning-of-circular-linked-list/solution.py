class Solution:
    def insertAtBeginning(self, tail, key):
        node=Node(key)
        node.next=tail.next
        tail.next=node
        return node
