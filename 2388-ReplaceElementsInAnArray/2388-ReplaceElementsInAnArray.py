# Last updated: 10/12/2026, 10:24:55 am
class Solution:
    def arrayChange(self, nums: list[int], op: list[list[int]]) -> list[int]:
        # This Code will Work Fine but it will fail for large input size
        # for i in op:
        #     for j in range(len(nums)):
        #         if(nums[j] == i[0]):
        #             nums[j] = i[1]
        # return nums

        idx = {}
        for i,x in enumerate(nums):
            idx[x] = i
        
        for val,rep in op:
            i = idx[val]
            idx[rep] = i
            nums[i] = rep
        return nums