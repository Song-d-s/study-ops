class Solution:
    def scoreOfParentheses(self, s):
        st = [0]
        for c in s:
            if c == '(':
                st.append(0)
            else:
                value = st.pop()
                st[-1] += max(1, 2 * value)
        return st[0]
