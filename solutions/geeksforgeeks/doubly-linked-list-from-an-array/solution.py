class Solution:
    def createDLL(self, arr):
        head=tail=Node(arr[0])
        for v in arr[1:]:
            node=Node(v)
            node.prev=tail
            tail.next=node
            tail=node
        return head
