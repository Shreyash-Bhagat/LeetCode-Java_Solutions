# Last updated: 1/12/2026, 5:44:41 pm
class Solution:
    def isUgly(self, n: int) -> bool:
        if n==1:
            return True
        if(n<=0):
            return False
        num = n
        while(num>1):
            if(num%2 == 0):
                num = num//2
            elif(num%3 == 0):
                num = num//3
            elif(num%5 == 0):
                num = num//5
            else:
                return False
        return True