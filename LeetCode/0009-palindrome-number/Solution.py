class Solution(object):
    def isPalindrome(self, x):
        num = str(x)
        rev = num[::-1]

        if num == rev :
            return True
        else:
            return False

        
        