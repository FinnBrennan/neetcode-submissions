class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        
        word_bag = {}
        for x in s: 
            word_bag[x] = word_bag.get(x,0) +1 


        # word_bag = 

        for y in t: 

            if y not in word_bag:
                return False

            word_bag[y] -=1 
            if word_bag[y] == 0:
                del word_bag[y]
        
        print(word_bag)
        if len(word_bag) !=0:
            return False
        return True
            

