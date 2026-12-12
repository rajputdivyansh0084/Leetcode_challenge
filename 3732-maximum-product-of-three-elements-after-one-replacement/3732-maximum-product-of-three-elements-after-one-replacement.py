class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        nums.sort()

        m = 100000

        a = sorted(nums, key=abs, reverse=True)
        ans = m * abs(a[0] * a[1])

        if len(nums) >= 4:
            x = nums[-1] * nums[-2] * nums[-3]
            y = nums[0] * nums[1] * nums[-1]
            ans = max(ans, x, y)

        return ans