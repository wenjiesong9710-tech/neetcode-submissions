class Solution:
    def isPalindrome(self, x: int) -> bool:
        if x < 0:
            return False
        
        original = x
        rev = 0

        while x > 0:
            rev = rev * 10 + x % 10 # x%10是取个位数
            x = x//10 #去掉最后一位（个位数）
        return rev == original
