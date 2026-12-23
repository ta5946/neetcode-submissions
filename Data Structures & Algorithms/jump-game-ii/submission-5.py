class Solution:
    def jump(self, nums: List[int]) -> int:
        solutions = [(0, 0)]
        farthest = 0
        while len(solutions) > 0:
            index, jumps = solutions.pop(0)

            if index == len(nums) - 1:
                return jumps

            max_jump = index + nums[index]
            for j in range(farthest + 1, max_jump + 1):
                solutions.append((j, jumps + 1))
            farthest = max(farthest, max_jump)
