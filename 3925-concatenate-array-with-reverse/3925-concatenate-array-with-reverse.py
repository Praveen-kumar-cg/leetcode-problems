class Solution:
    def concatWithReverse(self, nums: list[int]) -> list[int]:
        result=nums+nums[::-1]
        return result