class Solution:

    def encode(self, strs: List[str]) -> str:
        
        # strs = ["Hello","World"]


        result = []
        for string in strs: 
            result.append(f"{len(string)}#{string}")
        print (" ".join(result))
        return (" ".join(result))
        

    def decode(self, s: str) -> List[str]:
        result = []
        i = 0                          # i = where the current length number starts

        while i < len(s):
            # --- LENGTH STATE: find the '#' ---
            j = i
            while s[j] != '#':         # walk j forward over the digits
                j += 1
            # now: s[i:j] is the digits, and s[j] is the '#'
            length = int(s[i:j])

            # --- COUNTING STATE: grab the word ---
            word = s[j+1 : j+1+length]        # starts right after the '#', and is `length` long
            result.append(word)

            # --- JUMP to the next length ---
            i = j+2+length

        return result





                
            
