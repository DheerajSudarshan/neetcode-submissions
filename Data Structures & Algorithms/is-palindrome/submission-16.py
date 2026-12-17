class Solution:
    def isPalindrome(self, s: str) -> bool:
        
        l,r = 0, len(s) - 1
        
        s1 = s.lower()
        print(s1)
        while r >= l:
            if not s1[l].isalnum():
                l +=1
                continue
            if not s1[r].isalnum():
                r -= 1
                continue
            if s1[r]==s1[l]:
                l+=1
                r-=1
            else:
                return False
            print(s1[l:r+1])
        return True

            
