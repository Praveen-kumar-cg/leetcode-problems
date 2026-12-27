class Solution:
    def singleNumber(self, nums: list[int]) -> int:
        diff=0
        for num in nums:
            diff^=num
        return diff