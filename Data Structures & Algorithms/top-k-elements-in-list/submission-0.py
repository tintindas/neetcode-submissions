class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        counts = {}

        for num in nums:
            if num not in counts:
                counts[num] = 0
            counts[num] += 1

        sorted_by_value = sorted(counts.items(), key=lambda count: count[1], reverse=True)
        k_els = sorted_by_value[:k]
        return [k[0] for k in k_els]

