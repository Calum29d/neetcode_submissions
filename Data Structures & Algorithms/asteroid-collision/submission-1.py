class Solution:
    def asteroidCollision(self, asteroids: List[int]) -> List[int]:
        stack = []

        for a in asteroids:
            while stack and a < 0 and stack[-1] > 0:
                if abs(a) > stack[-1]:      # incoming is bigger
                    stack.pop()
                elif abs(a) < stack[-1]:    # stack top is bigger
                    a = 0
                else:                       # same size
                    a = 0
                    stack.pop()
            if a:
                stack.append(a)

        return stack