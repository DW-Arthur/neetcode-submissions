# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:
        # How do I use both the preorder and inorder array to build the binary tree
        # Can I just use one of them?
        # Let's just use preorder, since it's probabaly easier? Root- > left -> right
        # Do I use recursion for this?
        # I need to use inorder and preorder, for preorder, the first element of the array
        # is always going to be the root. Split the inorder array with the preorder's first
        # element, everthing to the left is the left subtree, and everything to the right is
        # the right subtree
        # Somehow use these to recurse down and mak
        def dfs(preorder, inorder):
            if not preorder or not inorder:
                return None
            root = TreeNode(preorder[0])
            mid = inorder.index(preorder[0])
            root.left = dfs(preorder[1:1+mid], inorder[:mid])
            root.right = dfs(preorder[mid + 1 :], inorder[mid + 1 :])
            return root
        return dfs(preorder, inorder)