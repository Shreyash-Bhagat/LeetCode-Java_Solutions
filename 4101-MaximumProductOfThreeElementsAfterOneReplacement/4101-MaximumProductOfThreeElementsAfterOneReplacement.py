# Last updated: 12/12/2026, 5:59:48 pm
class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        ans = 1
        z = []
        for i in nums:
            z.append(abs(i))
        z = sorted(z)
        n = len(z)-3
        ct = 0
        # print(z)
        for i in range(n,len(z)):
            if(i == n and ct<1):
                ans*=10**5
                ct+=1
            else:
                ans = abs(ans*z[i])
        return ans

