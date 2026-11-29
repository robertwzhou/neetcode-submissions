class Solution:
    def merge(self, nums1: List[int], m: int, nums2: List[int], n: int) -> None:
        """
        Do not return anything, modify nums1 in-place instead.
        """
        # nums1 valid elements are on the left
        # so we can replace nums1 elements from the right
        p1 = m - 1
        p2 = n - 1
        while p1 >= 0 and p2 >= 0:
            r = p1 + p2 + 1
            if nums1[p1] <= nums2[p2]:
                nums1[r] = nums2[p2]
                p2 -= 1
            else:
                nums1[r] = nums1[p1]
                p1 -= 1
        if p1 < 0:
            for i in range(p2 + 1):
                nums1[i] = nums2[i]
        # if p2 < 0:
        #     no more elements in p2
        #     no need to change nums1