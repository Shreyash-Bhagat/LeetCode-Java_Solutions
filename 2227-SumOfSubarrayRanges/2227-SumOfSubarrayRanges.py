# Last updated: 20/12/2026, 10:15:51 am
class Solution:
    def subArrayRanges(self, nums: list[int]) -> int:
        ans = 0
        for i in range(len(nums)):
            maxx = -inf
            minn = inf
            for j in range(i,len(nums)):
                if(nums[j] > maxx):
                    maxx = nums[j]
                if(nums[j] < minn):
                    minn = nums[j]
                ans += maxx - minn
        return ans