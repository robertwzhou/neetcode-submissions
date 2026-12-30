class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        output = [1 for _ in range(len(nums))]
        factor = 1
        for i in range(len(nums) - 1):
            factor *= nums[i]
            output[i + 1] *= factor
        factor = 1
        for i in range(len(nums) - 1, 0, -1):
            factor *= nums[i]
            output[i - 1] *= factor
        return output