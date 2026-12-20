class Solution:
    def countDigits(self, num: int) -> int:
        temp=num
        result=0
        while num>0:
            digit=num%10
            if temp%digit==0:
                result+=1
            num=num//10
        return result
