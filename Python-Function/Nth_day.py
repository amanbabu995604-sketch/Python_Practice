class Solution:
    def nthDay(self, d: int, n: int) -> int:
        """ code here """
        days_gap = d - n
        required_day = days_gap % 7
        return required_day

obj = Solution()
print(obj.nthDay(5,9))