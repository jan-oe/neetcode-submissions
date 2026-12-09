class Solution:
    def isPalindrome(self, s: str) -> bool:
        lidx = 0
        ridx = len(s)-1
        s = s.lower()
        if len(s) == 1 or len(s) == 0:
            return True
        while lidx < ridx:
            while lidx < ridx and not s[lidx].isalnum():
                lidx += 1
            while lidx < ridx and not s[ridx].isalnum():
                ridx -= 1
            if s[lidx] != s[ridx]:
                return False
            lidx += 1
            ridx -= 1
        return True