# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def getMinimumDifference(self, root: Optional[TreeNode]) -> int:
        self.res = float('inf')
        self.prev = None
        def inorder(root):
            if root:
                inorder(root.left)
                if self.prev is not None:
                    self.res=min(self.res,abs(root.val-self.prev))
                self.prev = root.val
                inorder(root.right)
        inorder(root)
        return self.res
        

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna