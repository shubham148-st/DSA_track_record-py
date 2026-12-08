class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        n = len(nums)
        total_sum = sum(nums)

        left_sum = 0
        min_diff = float("inf")
        best_idx = 0

        for i, val in enumerate(nums):
            left_sum += val
            left_avg = left_sum // (i + 1)

            if i < n - 1:
                right_sum = total_sum - left_sum
                right_avg = right_sum // (n - i - 1)
            else:
                right_avg = 0

            diff = abs(left_avg - right_avg)
            if diff < min_diff:
                min_diff = diff
                best_idx = i

        return best_idx