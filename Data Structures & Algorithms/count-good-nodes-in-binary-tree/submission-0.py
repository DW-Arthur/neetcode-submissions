# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        # Compare from the bottom up
        # Do I always use root node as the max value?
        # Every single node I visit, if it bigger than the root node, and perhaps
        # the value above, it is greater? I essentailly have to go all the way down, 
        # and come up and compare each node until I reach the root node
        # Maybe I just compare the value to the root node, than increase the result and 
        # subtract the result until I reach one of the end
        start = root.val
        result = [0]
        def dfs(root, start):
            if root is None:
                return True
            if root.val >= start:
                result[0] +=1
                start = root.val
            dfs(root.left, start)
            dfs(root.right, start)
        dfs(root, root.val)
        return result[0]