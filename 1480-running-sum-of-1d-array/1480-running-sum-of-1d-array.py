class Solution:
    def runningSum(self, nums: list[int]) -> list[int]:
        res=[]
        for i in range(len(nums)):
            if i==0:
                res.append(nums[i])
            else:
                res.append(nums[i]+res[i-1])
        return res