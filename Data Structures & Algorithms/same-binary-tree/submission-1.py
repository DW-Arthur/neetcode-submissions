# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
        def dfs(left, right):
            if left and not right:
                return False
            if not left and right:
                return False
            if not left and not right:
                return True
            leftCheck = dfs(left.left, right.left)
            rightCheck = dfs(left.right, right.right)
            return left.val == right.val and leftCheck and rightCheck
        final = dfs(p, q)
        return final
        