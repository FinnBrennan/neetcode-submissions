class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
            
        cars = dict(sorted(zip(position, speed), reverse=True))
        stack = []
        for car in cars.items():


            # if the stack is empty:
            # push the current car onto it (this becomes a)
            if not stack:
                stack.append(car)

            # elif:
            # check does the car intersect with the car on top of the stack:
            else:
                top = stack[-1]
                if (
                    top[1] < car[1]
                    and ((top[1] * car[0]) - (car[1] * top[0])) / (top[1] - car[1])
                    <= target
                ):
                    pass
                else:
                    stack.append(car)

        return len(stack)