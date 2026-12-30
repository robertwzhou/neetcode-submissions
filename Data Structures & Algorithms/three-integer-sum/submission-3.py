class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        triplets = []
        i = 0
        while i < len(nums) - 2:
            if i == 0 or nums[i] != nums[i - 1]:
                l = i + 1
                r = len(nums) - 1
                while l < r:
                    def forward(left: int):
                        left += 1
                        while left < r and nums[left] == nums[left - 1]:
                            left += 1
                        return left
                    def backward(right: int):
                        right -= 1
                        while l < right and nums[right] == nums[right + 1]:
                            right -= 1
                        return right
                    if nums[l] + nums[r] < -nums[i]:
                        l = forward(l)
                    elif nums[l] + nums[r] > -nums[i]:
                        r = backward(r)
                    else:
                        triplets.append([nums[i], nums[l], nums[r]])
                        l = forward(l)
                        r = backward(r)
            i += 1
        return triplets