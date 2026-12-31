class Solution:
    def fourSum(self, nums: List[int], target: int) -> List[List[int]]:
        nums.sort()
        n = len(nums)
        l = 0
        res = []
        while l < n - 3:
            if l > 0 and nums[l] == nums[l - 1]:
                l += 1
                continue
            for i in range(l + 1, n - 2):
                if i > l + 1 and nums[i] == nums[i - 1]:
                    continue
                left, right = i + 1, n - 1
                while left < right:
                    cur = nums[l] + nums[i] + nums[left] + nums[right]
                    if cur == target:
                        res.append([nums[l], nums[i], nums[left], nums[right]])
                        while left < right and nums[left + 1] == nums[left]:
                            left += 1
                        while left < right and nums[right - 1] == nums[right]: 
                            right -= 1
                        left += 1
                        right -= 1
                    elif cur < target:
                        left += 1
                    else:
                        right -= 1
            l += 1
        return res
