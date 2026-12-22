# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:
        position = {}
        for i in range(len(inorder)):
            position[inorder[i]] = i
        def dfs(preorder, inorder, in_start):
            if not preorder or not inorder:
                return None
            root = TreeNode(preorder[0])
            # Convert global index to local slice index by subtracting in_start
            mid = position[preorder[0]] - in_start
            root.left = dfs(preorder[1:1+mid], inorder[:mid], in_start)
            root.right = dfs(preorder[mid + 1 :], inorder[mid + 1 :], in_start+mid+1)
            return root
        return dfs(preorder, inorder, 0)