class Solution:
    def pivotArray(self, nums: list[int], pivot: int) -> list[int]:
        smalllst=[]
        largelst=[]
        middle=[]
        for ch in nums:
            if ch>pivot:
                largelst.append(ch)
            elif ch<pivot:
                smalllst.append(ch)
            else:
                middle.append(ch)
        result=smalllst+middle+largelst
        return result