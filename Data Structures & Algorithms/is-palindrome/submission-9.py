class Solution:
    def isPalindrome(self, s: str) -> bool:
        # 2 pointers, first simplify the string to its purest form, then we move the 
        # left and right pointers until they meet in the middle
        left,right = 0, len(s)-1
        while left < right:
            while not s[left].isalnum() and left <len(s)-1 and left <right:
                left +=1
            while not s[right].isalnum() and right >0 and left <right:
                right -=1
            if s[left].lower() != s[right].lower():
                return False
            left +=1
            right -=1
        return True