# Last updated: 24/12/2026, 10:44:00 am
class Solution:
    def bulbSwitch(self, n: int) -> int:
        # z = [1]*n
        # ans = 0
        # for i in range(1,len(z),2):
        #     z[i] = 0 
        # print(z)
        # k = 2
        # while(k<=n):
        #     for i in range(k,len(z),k+1):
        #         if(z[i]==1):
        #             z[i]= 0
        #         else:
        #             z[i]=1
        #     k+=1
        # print(z)
        # for i in range(len(z)):
        #     if(z[i]==1):
        #         ans+=1
        # return ans

        return math.isqrt(n)
        
