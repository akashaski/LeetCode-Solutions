
from typing import List

class Solution:
    def maxArea(self, height: List[int]) -> int:
        left = 0
        right = len(height) - 1
        max_water = 0

        while left < right:
            width = right - left
            current_height = min(height[left], height[right])

            area = width * current_height
            max_water = max(max_water, area)

            if height[left] < height[right]:
                left += 1
            else:
                right -= 1

        return max_water


# Test Cases
solution = Solution()

print("Output:", solution.maxArea([1, 8, 6, 2, 5, 4, 8, 3, 7]))
print("Output:", solution.maxArea([1, 1]))

