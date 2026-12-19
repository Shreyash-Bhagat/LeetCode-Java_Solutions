# Last updated: 19/12/2026, 8:33:19 pm
class Solution:
    def countSubarrays(self, nums: list[int]) -> int:
        ans = 0
        # for i in range(len(nums)):
        #     st = nums[i]
        #     count = 1
        #     for j in range(i + 1, len(nums)):
        #         if nums[j] == nums[i]:
        #             if count < 2:
        #                 ans += 1
        #                 count += 1
        data = set()
        for i in reversed(nums):
            if i in data:
                ans+=1
            else:
                data.add(i)
        return ans
