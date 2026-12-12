class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        u = set(nums)
        longest = 0

        for n in nums:
            if n - 1 not in u:
                length = 0
                while (n + length) in u:
                    length += 1
                longest = max(length, longest)
        
        return longest
        
