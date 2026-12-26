# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, x):
#         self.val = x
#         self.left = None
#         self.right = None

class Solution:
    def getTargetCopy(self, original: TreeNode, cloned: TreeNode, target: TreeNode) -> TreeNode:
        def dfs(root,rootreal):
            if root:
                left = dfs(root.left,rootreal.left)
                if left is not None:
                    return left
                if root == target:
                    return rootreal
                right = dfs(root.right,rootreal.right)
                if right is not None:
                    return right
        return dfs(original,cloned)

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna