class Solution:
    def isHappy(self, n: int) -> bool:
        memo = set([])

        summ = 0
        num = n

        while num != 1 and num not in memo:
            summ = 0
            memo.add(num)

            while num > 0:
                digit = num % 10
                num //= 10
                summ += digit*digit

            num = summ
           
        return num == 1
            
        