class Solution:
    def isPalindrome(self, s: str) -> bool:
        

        

        word = [x.lower() for x in s if x.isalnum() ]

        l_pointer, r_pointer = 0, len(word)-1

        while r_pointer > l_pointer:

            if word[l_pointer] != word[r_pointer]:
                return False
            l_pointer +=1
            r_pointer -=1
        return True


        print(word)