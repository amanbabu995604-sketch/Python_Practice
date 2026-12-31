class Solution:

    # declare the variable count here
    count = 0
    def utility(self):

        # make count variable global
        global count

        # Increase the count by 1
        self.count += 1

        # Print the count
        print(self.count, end=' ')
            
obj = Solution()
print(obj.utility())
print(obj.utility())
print(obj.utility())
print(obj.utility())
print(obj.utility())