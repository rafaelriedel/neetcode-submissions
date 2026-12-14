class Solution:
    def isPalindrome(self, s: str) -> bool:
        replaceable = ' ?.,\':![]{}()@#$%ˆ'
        for c in replaceable:
            s = s.replace(c, '')
        s = s.upper()

        left, right = 0, len(s) - 1

        while left < right:
            if s[left] == s[right]:
                left += 1
                right -= 1
                continue
            else:
                return False
        
        return True
