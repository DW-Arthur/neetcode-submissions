# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        # BFS
        result = []
        q = collections.deque()
        q.append(root)
        while q:
            currentLen = len(q)
            currentlevel = []
            for i in range(currentLen):
                node = q.popleft()
                if node:
                    currentlevel.append(node.val)
                    q.append(node.left)
                    q.append(node.right)
            if currentlevel:
                result.append(currentlevel)
        return result
