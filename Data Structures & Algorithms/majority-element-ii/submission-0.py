class Solution:
    def majorityElement(self, nums: List[int]) -> List[int]:
        mapping = defaultdict(int)
        target = len(nums) / 3
        res = set()
        for num in nums:
            mapping[num] += 1
            if mapping[num] > target:
                res.add(num)
        return list(res)