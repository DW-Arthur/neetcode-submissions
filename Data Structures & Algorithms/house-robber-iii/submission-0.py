# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def rob(self, root: Optional[TreeNode]) -> int:
        # Do I just make sure if node has no children, I can add it to the total
        # I have to figure the max node to rob first, if i steal the current node
        # I can't steal either node's left nor node's right, since they are directly linked
        # The most bottom nodes are not often automically added I guess, since if the second
        # last level node is a like a billion value, and the most bottom node is like 1
        # Use bottom up dfs, post-order dfs
        # At each node, 2 choices, rob the current node + the left and right node when they
        # are not robbed
        # 2nd choice, skip the node, return 0 up, return the best possible amount from left
        # and right , whether robbed or skipped
        # I need to return 2 values upwards, robbed and not-robbed
        # combine left_pair and right_pair: with_root = node.val + left[1]  + right[1]
        # withoutroob = max(left) + max(right)
        def dfs(root):
            # 2 returns, robbed, not robbed
            if root is None:
                return 0, 0
            # robbing current
            left = dfs(root.left)
            right = dfs(root.right)
            robbed = root.val + left[1] + right[1]
            notRobbed = max(left[0], left[1]) + max(right[0], right[1])
            return robbed, notRobbed
        return max(dfs(root))
