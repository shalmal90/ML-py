import math

class Solution:
    def isPalindrome(self, x):
        reverse = 0
        while(x>reverse):
            reverse = reverse*10 + x%10
            x = math.floor(x/10)
        return x == reverse or x == math.floor(reverse/10)
    
solution_val = Solution()
print(solution_val.isPalindrome(121))
print(solution_val.isPalindrome(-121))