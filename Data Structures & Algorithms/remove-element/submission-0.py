class Solution:
    def removeElement(self, nums: List[int], val: int) -> int:
        k = 0
        for cur in range(len(nums)):
            if nums[cur] == val:
                continue
            else:
                nums[k] = nums[cur]
                k += 1
        return k