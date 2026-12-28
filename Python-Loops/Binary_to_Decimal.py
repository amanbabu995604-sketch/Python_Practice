class Solution:
	def binaryToDecimal(self, b):
		## code here
		decimal = 0
		power = 0
		for digit in b[::-1]:
			decimal += int(digit)*(2**power)
			power += 1
		return decimal

obj = Solution()
b = "1010010"
print(obj.binaryToDecimal(b))
	
	
		