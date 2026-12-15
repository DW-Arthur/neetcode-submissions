# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def deleteNode(self, root: Optional[TreeNode], key: int) -> Optional[TreeNode]:
        # Travel to the node,
        # Using trust-fall recursion method, I trust that the recursion will return the 
        # correct node upe
        def dfs(root, key):
            if root is None:
                return None
            if key == root.val:
                if not root.left and not root.right:
                    return None
                if not root.left:
                    return root.right
                if not root.right:
                    return root.left
               # Case 3: 2 children -> find inorder successor (min in right subtree)
                curr = root.right
                while curr.left:
                    curr = curr.left
                root.val = curr.val
                # Recursively delete the duplicate successor node from the right subtree
                root.right = dfs(root.right, curr.val)
            elif key > root.val:
                root.right = dfs(root.right, key)
            else:
                root.left = dfs(root.left, key)
            return root
        return dfs(root, key)
        