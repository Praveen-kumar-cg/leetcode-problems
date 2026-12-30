class Solution:
    def reverseWords(self, s: str) -> str:
        res=[]
        for ch in s.split():
            res.append(ch[::-1])
        return " ".join(res)
