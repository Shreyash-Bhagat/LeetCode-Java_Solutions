# Last updated: 19/12/2026, 8:11:55 pm
class Solution:
    def extremumRatioSum(self, nums: list[int]) -> float:
        ans = 0
        for i in range(len(nums)):
            minn = inf
            maxx = -inf
            for j in range(i,len(nums)):
                for k in range(i,j+1):
                    if(nums[k]<minn):
                        minn = nums[k]
                    if(nums[k]>maxx):
                        maxx = nums[k]
                ans+=(maxx/minn)
        return ans
            
                
                
                
                