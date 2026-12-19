class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        n = len(temperatures)
        ls = [0] * n 
        stack = []
        for i, x in enumerate(temperatures):
            while stack and x > temperatures[stack[-1]]:
                j = stack.pop()
                ls[j] = i-j
            stack.append(i)
        return ls
            

