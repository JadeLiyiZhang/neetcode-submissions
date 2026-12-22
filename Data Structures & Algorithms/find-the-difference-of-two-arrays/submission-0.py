class Solution:
    def findDifference(self, nums1: List[int], nums2: List[int]) -> List[List[int]]:
        mapping_1 = defaultdict(int)
        mapping_2 = defaultdict(int)
        for num in nums1:
            mapping_1[num] += 1
        for num in nums2:
            mapping_2[num] += 1
        
        answer = [[] for _ in range(2)]
        for num in mapping_1.keys():
            if num not in mapping_2:
                answer[0].append(num)
        for num in mapping_2.keys():
            if num not in mapping_1:
                answer[1].append(num)
        return answer
        