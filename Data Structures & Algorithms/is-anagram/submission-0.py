class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        s_letter_count = [ 0 for _ in range(26)]
        t_letter_count = [ 0 for _ in range(26)]

        for i in range(len(s)):
            s_letter_count[ord(s[i]) - ord('a')] += 1
            t_letter_count[ord(t[i]) - ord('a')] += 1
        
        for i in range(len(s_letter_count)):
            if s_letter_count[i] != t_letter_count[i]:
                return False

        return True
        
        