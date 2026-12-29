class Node:
    def __init__(self,x):
        self.data=x
        self.prev=self.next=self
class myDeque:
    def __init__(self):
        self.end=Node(-1)
    def add(self,left,x):
        node=Node(x)
        node.prev,node.next=left,left.next
        left.next=node.next.prev=node
    def remove(self,node):
        node.prev.next=node.next
        node.next.prev=node.prev
    def insertFront(self,x): self.add(self.end,x)
    def insertRear(self,x): self.add(self.end.prev,x)
    def deleteFront(self): self.remove(self.end.next)
    def deleteRear(self): self.remove(self.end.prev)
    def getFront(self): return self.end.next.data
    def getRear(self): return self.end.prev.data
