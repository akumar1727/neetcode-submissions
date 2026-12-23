class Solution:
    def isPalindrome(self, s: str) -> bool:
        p1 = 0
        p2 = len(s)-1

        s=s.lower()

        #abcba len = 5 5//2 = 2

        while p1 != p2 and p1 <= len(s)//2:
            if not s[p1].isalnum():
                p1+=1
                continue
            if not s[p2].isalnum():
                p2-=1
                continue
            if s[p1] != s[p2]:
                return False
            p1+=1
            p2-=1
        return True

        