class Solution:
    def vowelStrings(self, words: List[str], queries: List[List[int]]) -> List[int]:
        prefix = [0]
        for word in words:
            if word[0] in 'aeiou' and word[-1] in 'aeiuo':
                prefix.append(prefix[-1] + 1)
            else:
                prefix.append(prefix[-1])
        ans = []
        for start, end in queries:
            ans.append(prefix[end + 1] - prefix[start])
        return ans