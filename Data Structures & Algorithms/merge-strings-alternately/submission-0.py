class Solution:
    def mergeAlternately(self, word1: str, word2: str) -> str:
        cur_1, cur_2 = 0, 0
        word = ''
        while cur_1 < len(word1) and cur_2 < len(word2):
            word += word1[cur_1]
            word += word2[cur_2]
            cur_1 += 1
            cur_2 += 1
        if cur_1 < len(word1):
            word += word1[cur_1:]
        if cur_2 < len(word2):
            word += word2[cur_2:]
        return word