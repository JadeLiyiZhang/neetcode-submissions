class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        prefix = defaultdict(int)
        prefix[0] = 1
        _sum = 0
        res = 0
        for num in nums:
            _sum += num
            res += prefix[_sum - k]
            prefix[_sum] += 1
        return res