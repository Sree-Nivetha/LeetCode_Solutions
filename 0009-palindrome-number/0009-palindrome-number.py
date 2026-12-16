class Solution:
    def isPalindrome(self, x: int) -> bool:
        num = x
        rev = 0
        while x>0:
            n = x%10
            rev = rev*10 + n
            x//=10

        if num==rev:
            return True
        else:
            return False