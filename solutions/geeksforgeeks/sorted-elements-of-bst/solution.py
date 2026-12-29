class Solution:
    def getSortedOrder(self, root):
        ans=[]
        st=[]
        while root or st:
            while root:
                st.append(root)
                root=root.left
            root=st.pop()
            ans.append(root.data)
            root=root.right
        return ans
