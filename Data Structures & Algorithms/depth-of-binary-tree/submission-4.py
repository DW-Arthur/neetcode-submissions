# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxDepth(self, root: Optional[TreeNode]) -> int:
        # dfs
        result = [0]
        def dfs(root,level):
            if root is None:
                return
            level +=1
            dfs(root.left, level)
            dfs(root.right, level)
            result[0] = max(level,result[0])
        dfs(root, 0)
        return result[0]