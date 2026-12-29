class Solution:
    def insertIntoEmpty(self, last, data):
        node=Node(data)
        node.next=node
        return node
