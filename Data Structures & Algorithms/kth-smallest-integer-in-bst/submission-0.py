# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        # naive is to dfs and iterate all the nodes in an array, sort it, and return 
        # the smallest kth smallest element
        # Using recursion? recurse all the way down, using inorder traversal. When you
        # reach the end, when recursing up, and 1, and on the kth element, store the result?
        # Do i just never recurse to the right side?
        result = [0]
        count = [0]
        count[0] = k
        def dfs(root):
            if root is None:
                return
            if count[0] ==0:
                return
            dfs(root.left)
            count[0] -=1
            if count[0] == 0:
                result[0] = root.val
                return
            dfs(root.right)
        dfs(root)
        return result[0]