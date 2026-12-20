# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        # Binary Search tree works when I left is smaller and right is bigger
        # I need to pass the max/ min value at every recursion turn
        # Every value of the right node must be bigger than the root node, it can't be 
        # local
        def dfs(root, low, high):
            if root is None:
                return True
            if root.val < low or root.val > high:
                return False
            leftCheck = dfs(root.left, low, root.val)
            rightCheck = dfs(root.right, root.val, high)
            return leftCheck and rightCheck

        return dfs(root, float('-inf'), float('inf'))

