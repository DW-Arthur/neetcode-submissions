# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:   
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        # Use the string method
        # Go through preorder traversal method, add the null pointers to an array
        # Then check if the subroot's preorder traversal method is in the treeA
        # Do I just need a single preorder method?
        # How do i differentiate between the 2 result arrays
        first, second = [], []
        def dfs(root,array):
            if not root:
                array.append("#")
                return
            array.append(f",{root.val}")
            dfs(root.left, array)
            dfs(root.right, array)
        dfs(root, first)
        dfs(subRoot, second)
        # Assumming the root traversal and the array appending worked
        return "".join(second) in "".join(first)