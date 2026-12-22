class Solution:
    def finalValueAfterOperations(self, operations: list[str]) -> int:
        result=0
        for i in operations:
            result += 1 if i in ("++X", "X++") else -1
        return result