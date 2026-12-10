class Solution:
    def arrayChange(self, nums: List[int], operations: List[List[int]]) -> List[int]:
        pos = {}

        for i in range(len(nums)):
            pos[nums[i]] = i

        for a, b in operations:
            i = pos[a]
            nums[i] = b
            pos[b] = i
            del pos[a]

        return nums