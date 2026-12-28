class Solution:
    def kidsWithCandies(self, candies: list[int], extraCandies: int) -> list[bool]:
        result=[]
        highest=max(candies)
        for ch in range(len(candies)):
            if candies[ch]+extraCandies>=highest:
                result.append(True)
            else:
                result.append(False)                
        return result