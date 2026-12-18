class Solution:
    def isPalindrome(self, s: str) -> bool:
        i, j = 0, len(s)-1

        while i < j:
            while i < j and not s[i].isalnum() and i < len(s):
                i += 1
            while i < j and not s[j].isalnum() and j >= 0:
                j -= 1
            if j < i:
                break
            
            si = s[i].lower()
            sj = s[j].lower()
            if si != sj:
                return False
            i += 1
            j -= 1

        return True
            
