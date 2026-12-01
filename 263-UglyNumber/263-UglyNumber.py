# Last updated: 1/12/2026, 5:41:32 pm
class Solution:
    def isUgly(self, n: int) -> bool:
        if n==1:
            return True
        if(n<=0):
            return False
        num = n
        for i in (2,3,5):
            while (num%i == 0):
                num = num//i
        return num==1