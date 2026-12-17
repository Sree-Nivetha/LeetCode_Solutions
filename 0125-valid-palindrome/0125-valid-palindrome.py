class Solution:
    def isPalindrome(self, s: str) -> bool:
        if s==" ":
            return True
        
        s = s.lower()
        word = ""
        for i in s:
            if i.isalnum():
                word+=i

        rev_s = word[::-1]

        return word==rev_s