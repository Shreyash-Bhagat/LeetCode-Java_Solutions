# Last updated: 8/12/2026, 12:15:47 pm
class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        k = 1
        zavg = []
        zsum = []
        n = len(nums)-1
        summ = sum(nums)
        pre = 0
        for i in nums:
            pre+=i
            zavg.append(pre//k)
            if n!=0:
                zsum.append(abs(summ-pre)//n)
            else:
                zsum.append(0)
            n-=1
            k+=1
        minn = inf
        ans = 0
        for i in range(len(zavg)):
            if(minn > abs(zavg[i] - zsum[i])):
                minn = abs(zavg[i] - zsum[i])
                ans = i
        return ans

            


