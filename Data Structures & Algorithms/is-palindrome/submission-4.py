class Solution:
    def isPalindrome(self, s: str) -> bool:
        # 2 pointers, first simplify the string to its purest form, then we move the 
        # left and right pointers until they meet in the middle
        check = ''
        for i in s:
            if i.isalpha():
                check += i.lower()
        left, right =0 , len(check)-1
        print(check)
        if len(check) ==1:
            return False
        while left < right:
            if check[left] != check[right]:
                return False
            left +=1
            right -=1
        return True