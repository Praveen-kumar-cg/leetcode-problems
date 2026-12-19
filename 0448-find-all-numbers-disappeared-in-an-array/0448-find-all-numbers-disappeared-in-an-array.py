class Solution:
    def findDisappearedNumbers(self, nums: list[int]) -> list[int]:
        nums_sets=set(nums)
        result=[]
        for ch in range(1,len(nums)+1):
            if ch not in nums_sets:
                result.append(ch)
        return result 