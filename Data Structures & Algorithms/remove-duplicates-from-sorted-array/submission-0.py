class Solution:
    def removeDuplicates(self, nums: List[int]) -> int:
        pre = nums[0]
        cur = 1
        for i in range(1, len(nums)):
            if nums[i] == pre:
                continue
            else:
                pre = nums[i]
                nums[cur] = nums[i]
            cur += 1
        return cur