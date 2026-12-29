class Solution:
    def circularLinkedList(self, arr):
        head=tail=Node(arr[0])
        for v in arr[1:]:
            tail.next=Node(v)
            tail=tail.next
        tail.next=head
        return head
