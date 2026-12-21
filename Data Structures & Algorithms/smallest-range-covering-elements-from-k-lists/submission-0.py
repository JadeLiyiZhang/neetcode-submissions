from collections import defaultdict
class Solution:
    def smallestRange(self, nums: List[List[int]]) -> List[int]:
        mapping = defaultdict(list)
        position = []
        for i, num in enumerate(nums):
            for n in num:
                position.append(n)
                mapping[n].append(i)
        position = sorted(mapping.keys())
        valid = defaultdict(int)
        l, r = 0, 0
        ans = []
        best_len = float('inf')
        for r in range(len(position)):
            for v in mapping[position[r]]:
                valid[v] += 1
            while len(valid) == len(nums):
                if position[r] - position[l] < best_len:
                    best_len = position[r] - position[l]
                    ans = [position[l], position[r]]
                for v in mapping[position[l]]:
                    valid[v] -= 1
                    if valid[v] == 0:
                        del valid[v]
                l += 1
        return ans
