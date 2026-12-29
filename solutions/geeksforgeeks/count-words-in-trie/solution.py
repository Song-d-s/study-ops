class Solution:
    def wordCount(self, root):
        stack = [root]
        count = 0
        while stack:
            node = stack.pop()
            count += int(node.isEndOfWord)
            stack.extend(c for c in node.children if c is not None)
        return count
