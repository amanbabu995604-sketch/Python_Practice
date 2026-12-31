## print the first digit of an integer-->

class Solution:
    def firstDigit(self, n: int) -> int:
       # code here
       a = len(str(n)) - 1
       b = 10
       first_digit = n // b**a
       return first_digit

obj = Solution()
n = 758303588
print(obj.firstDigit(n))