class Solution:
    def validPalindrome(self, s: str) -> bool:
        def check(l, r, flag):
            if l == r or l > r:
                return True
            if s[l] != s[r] and not flag:
                flag = True
                return check(l + 1, r, flag) or check(l, r - 1, flag)
            if s[l] == s[r]:
                return check(l + 1, r - 1, flag)
            return False
        
        l, r = 0, len(s) - 1
        return check(l, r, False)
