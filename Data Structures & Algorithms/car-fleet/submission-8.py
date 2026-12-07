class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:



        # sort based on position (descending)

        # loop through cars


        stack = []

        cars = sorted(zip(position, speed),reverse = True)

        for car in cars:
            

            if not stack or car[1] <= stack[-1][1]:
                stack.append(car)
            else: 
                sp = stack[-1][0]
                ss = stack[-1][1]
                cp = car[0]
                cs = car[1]



                y = ( (ss*cp) - (cs*sp) ) / (ss-cs)

                if y <=target:
                    pass
                else: 
                    stack.append(car)
        return len(stack)

        #y = 1*4) - (2*7) 4-14 = -10 / 10 





       
        