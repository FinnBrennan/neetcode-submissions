class Solution:
    def isPalindrome(self, s: str) -> bool:
        

        

        s = [x.lower() for x in s if x.isalnum()]

        index = 0
        for backwards_char in s[::-1]:

            if s[index].lower() == backwards_char:
                index += 1
                continue
            return False

        return True


        

