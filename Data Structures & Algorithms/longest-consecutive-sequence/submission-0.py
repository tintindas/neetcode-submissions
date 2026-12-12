class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        u = set(nums)
        seqs = {}
        for num in nums:
            if num - 1 not in u:
                seqs[num] = []
        
        for k in seqs.keys():
            el = k
            while el in u:
                seqs[k].append(el)
                el += 1
        
        return max([len(v) for v in seqs.values()], default=0)
