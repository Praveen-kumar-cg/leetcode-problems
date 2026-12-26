class Solution:
    def shuffle(self, nums: List[int], n: int) -> List[int]:
        res=[]
        left=0
        right=n
        while left<n:
            res.extend([nums[left],nums[right]])
            left+=1
            right+=1

        return res