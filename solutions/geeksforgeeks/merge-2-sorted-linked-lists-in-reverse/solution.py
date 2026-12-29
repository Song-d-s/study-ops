class Solution:
    def mergeResult(self, head1, head2):
        ans = None
        while head1 or head2:
            if not head2 or (head1 and head1.data<=head2.data):
                node,head1 = head1,head1.next
            else:
                node,head2 = head2,head2.next
            node.next = ans
            ans = node
        return ans
