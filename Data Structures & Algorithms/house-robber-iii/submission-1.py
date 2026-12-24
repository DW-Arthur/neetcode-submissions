# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def rob(self, root: Optional[TreeNode]) -> int:
        # Process the each node as robbed and not robbed
        def dfs(root):
            if root is None:
                return 0, 0
            # process the node
            left = dfs(root.left)
            right = dfs(root.right)
            # The return values are robbed and not robbed array
            # I need to get the max of robbed and not robbed
            maxLeft = max(left[0], left[1])
            maxRight = max(right[0], right[1])
            robbed = root.val + left[1] + right[1]
            notRobbed = maxLeft + maxRight
            return robbed, notRobbed
        return max(dfs(root))
        