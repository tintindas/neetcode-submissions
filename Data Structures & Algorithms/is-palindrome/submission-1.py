class Solution:
    def isPalindrome(self, s: str) -> bool:
        new_s = ""
        for c in s:
            if c.isalnum():
                new_s += c.lower()

        l = 0
        r = len(new_s) - 1

        while l < r:
            while l < r and not new_s[l].isalnum():
                l += 1
            while r > l and not new_s[r].isalnum():
                r -= 1
            if new_s[l] != new_s[r]:
                return False
            l += 1
            r -= 1
        
        return True