class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        left = []
        prod = 1
        for i in range(len(nums)):
            prod *= nums[i]
            left.append(prod)

        right = [1] * len(nums)
        prod = 1
        for i in range(len(nums)-1, 0, -1):
            prod *= nums[i]
            right[i] = prod
        
        res = [right[1]]
        for i in range(1, len(nums)-1):
            res.append(left[i-1] * right[i+1])
        res.append(left[len(nums)-2])

        return res