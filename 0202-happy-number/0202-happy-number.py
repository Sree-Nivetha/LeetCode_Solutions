class Solution:
    def isHappy(self, n: int) -> bool:
        def calculateSum(n):
            num = n
            total = 0
            while (num>0):
                temp = num % 10
                total += temp*temp
                num = num//10
            return total
        
        while n>=10:
            n = calculateSum(n)

        if n==1 or n==7:
            return True
        else:
            return False