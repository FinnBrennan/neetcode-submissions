class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        
        if len(s) != len(t):
            return False 


        word_bag = {}
        for x in s: 
            word_bag[x] = word_bag.get(x,0) +1 

        for y in t: 
            if y not in word_bag or word_bag[y] == 0:
                return False

            word_bag[y] -=1 
        return True
        
        
            

