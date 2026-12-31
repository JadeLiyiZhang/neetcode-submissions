class Solution:
    def rotate(self, nums: List[int], k: int) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        if len(nums) == 1:
            return
        def reverse(l, r):
            if l == r:
                return
            while l < r:
                nums[l], nums[r] = nums[r], nums[l]
                l += 1
                r -= 1
        n = len(nums) - 1
        k = k % (n + 1)
        reverse(0, n)
        reverse(0, k - 1)
        reverse(k, n)