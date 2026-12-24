# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def removeLeafNodes(self, root: Optional[TreeNode], target: int) -> Optional[TreeNode]:
        # At each node, assume the root.left and root.right has returned the correct nodes
        # upward
        # if the current node.val is target ,return none upwards
        def dfs(root,target):
            if root is None:
                return
            root.left = dfs(root.left, target)
            root.right = dfs(root.right, target)
            if root.val == target and not root.left and not root.right:
                return None
            return root
        return dfs(root,target)