class Solution:
    def sortColors(self, nums: List[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        # binary search, split it into left, middle, and right
        # 2 pointers, left, and right
        # left starts at the beginning, right starts and the end
        # anything before left is 0, anything after right is 2
        # Anything between left and right are 1
        # Theres an edge case to check when I need to swap 1 and 2
        # Iterate through the array, if i index is 0, move 0 to the left, and move left
        # forward by 1; if i reaches a 2, move 2 to the end, and move the right by -1
        left, right = 0, len(nums)-1
        i = 0
        while i < right:
            if nums[i] ==0:
                nums[left] = 0
                left +=1
                i+=1
                nums[left] = 1
            elif nums[i] ==1:
                i +=1
            elif nums[i] == 2:
                 #swap right and i 
                nums[i] = nums[right]
                nums[right] = 2
                right -=1