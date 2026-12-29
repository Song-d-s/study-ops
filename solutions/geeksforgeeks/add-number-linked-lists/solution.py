class Solution:
    def addTwoLists(self, head1, head2):
        def digits(node):
            a = []
            while node:
                a.append(node.data)
                node = node.next
            return a
        a,b = digits(head1),digits(head2)
        carry = 0
        head = None
        while a or b or carry:
            carry,d = divmod(carry+(a.pop() if a else 0)+(b.pop() if b else 0),10)
            node = Node(d)
            node.next = head
            head = node
        while head.next and not head.data:
            head = head.next
        return head
