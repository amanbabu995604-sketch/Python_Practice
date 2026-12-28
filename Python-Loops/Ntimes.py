class Solution:
    def printGfg(self, n: int) -> None:
        # code here
        for i in range(0,n):
            print("GFG", end=" ")

obj = Solution()
n = 8
print(obj.printGfg(n))