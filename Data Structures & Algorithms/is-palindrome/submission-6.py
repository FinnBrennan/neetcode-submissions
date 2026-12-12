class Solution:
    def isPalindrome(self, s: str) -> bool:
        
        l_pointer, r_pointer = 0, len(s)-1

        while r_pointer > l_pointer:

            if not s[l_pointer].isalnum():
                l_pointer +=1
                continue
            elif not s[r_pointer].isalnum():
                r_pointer -=1
                continue

            if s[l_pointer].lower() != s[r_pointer].lower():
                return False
            l_pointer +=1
            r_pointer -=1
        return True
