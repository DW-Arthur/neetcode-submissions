class Solution:
    def sortColors(self, nums: List[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        # use binary search
        # have a pointer keep going forward
        # have a left and right boundary
        # everything to the left must be 0, everthing to the right must be 2
        # everything in between left and right must be 1
        # when the pointer encounters 0, move it to left ,and move the left pointer forward
        # by 1
        # when the pointer encounters 2, move it to the right pointer, dont move the right 
        # pointer, because there could be an edge case
        #
        i = 0
        left,right =0, len(nums)-1
        while i <=right:
            if nums[i] == 0:
                nums[i] = nums[left]
                nums[left] =0
                left +=1
                i+=1
            elif nums[i] == 2:
                nums[i] = nums[right]
                nums[right] = 2
                right -=1
            elif nums[i] == 1:
                i+=1