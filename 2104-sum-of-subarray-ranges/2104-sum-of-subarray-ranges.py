
class Solution:
    def subArrayRanges(self, nums: List[int]) -> int:
        n = len(nums)
        ans = 0

        for i in range(n):
            mx = nums[i]
            mn = nums[i]

            for j in range(i, n):
                mx = max(mx, nums[j])
                mn = min(mn, nums[j])

                ans += mx - mn

        return ans
