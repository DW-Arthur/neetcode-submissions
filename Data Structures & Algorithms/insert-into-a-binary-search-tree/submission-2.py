# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def insertIntoBST(self, root: Optional[TreeNode], val: int) -> Optional[TreeNode]:
        # Use DFS, keep recursing down
        # If the inserted node is bigger than the current node, check right node, if it is
        # still bigger than the right node, go right
        # If the inserted node is smaller than the current node, check left node, if it is 
        # smaller than the left node, go left
        # Do I need to check the left and right node
        # I do need to check the left and right node
        # Check the left and right node, and see if it should replace the current root
        # If it does, replace the current, and pass the current down?
        # How do I recurse the re-organized node downwards
        # What happens if I need to insert the node in a null position
        def dfs(root,val):
            if not root:
                return TreeNode(val)
            if root.val < val:
                root.right = dfs(root.right,val)
            else:
                root.left = dfs(root.left, val)
            return root
        dfs(root,val)
        return root

