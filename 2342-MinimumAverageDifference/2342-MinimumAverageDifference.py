# Last updated: 8/12/2026, 12:18:04 pm
class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        k = 1
        zavg = []
        zsum = []
        indx = 0
        n = len(nums)-1
        summ = sum(nums)
        pre = 0
        minn = inf
        ans = 0
        for i in nums:
            pre+=i
            zavg.append(pre//k)
            if n!=0:
                zsum.append(abs(summ-pre)//n)
            else:
                zsum.append(0)
            n-=1
            k+=1
            if(minn > abs(zavg[indx] - zsum[indx])):
                minn = abs(zavg[indx] - zsum[indx])
                ans = indx
            indx+=1
        # for i in range(len(zavg)):
            
        return ans

            


