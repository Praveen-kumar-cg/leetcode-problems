class Solution:
    def maximumWealth(self, accounts: list[list[int]]) -> int:
        highest=0
        for i in accounts:
            total=sum(i)
            if total>highest:
                highest=total
        return highest