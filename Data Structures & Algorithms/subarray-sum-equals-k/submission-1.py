class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        prefix = defaultdict(int)
        prefix[0] = 1
        _sum = 0
        pre_sum = 0
        res = 0
        for num in nums:
            _sum += num
            res += prefix[_sum - k]
            pre_sum += num 
            prefix[pre_sum] += 1
        return res