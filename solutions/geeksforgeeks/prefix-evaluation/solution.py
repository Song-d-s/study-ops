class Solution:
    def evaluatePrefix(self, arr):
        import operator
        ops = dict(zip('+-*/^', (operator.add, operator.sub, operator.mul, operator.floordiv, operator.pow)))
        st = []
        for token in reversed(arr):
            if token in ops:
                st.append(ops[token](st.pop(), st.pop()))
            else:
                st.append(int(token))
        return st.pop()
