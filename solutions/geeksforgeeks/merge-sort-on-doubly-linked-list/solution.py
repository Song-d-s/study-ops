class Solution:
    def mergeSort(self, head):
        if not head or not head.next: return head
        slow,fast=head,head.next
        while fast and fast.next:
            slow,fast=slow.next,fast.next.next
        second=slow.next
        slow.next=second.prev=None
        a,b=self.mergeSort(head),self.mergeSort(second)
        first=tail=None
        while a or b:
            if not b or (a and a.data<=b.data):
                cur,a=a,a.next
            else:
                cur,b=b,b.next
            cur.prev=tail
            if tail: tail.next=cur
            else: first=cur
            tail=cur
        tail.next=None
        return first
