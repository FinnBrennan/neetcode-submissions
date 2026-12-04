class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        
        if len(strs) ==1:
            return [strs]

        #return results = key.val
        key = {}
        #where key = { the table, (act, cat):}

        # This:  takes 'act' -> [table] 
        
        for x in strs: 
            table = [0]*26
            for letter in x: 
                table[ord(letter)-ord('a')] +=1

            table = tuple(table)
            if table in key:
                key[table].append(x)
            else: 
                key[table] = [x]
        return list(key.values())



        # inputs: 
        # Array of strings [strs, str, str, str

        # Edge cases:
        # if lenstrs = 1 return strs 


        # output: 
        # 2d Array of strings 
        # [ 
        #     [act, cat ]
        #     []
        #     []

        # ]
