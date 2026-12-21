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
        
        ans = []
        while n>1:
            n = calculateSum(n)
            if n not in ans:
                ans.append(n)
            else:
                break

        return n==1