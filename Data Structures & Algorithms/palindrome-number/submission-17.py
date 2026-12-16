class Solution:
    def isPalindrome(self, x: int) -> bool:
        return str(x) == str(x)[::-1] #直接比较字符串，省去了负数判断