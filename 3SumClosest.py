
class Solution:
    def threeSumClosest(self, nums: list[int], target: int) -> int:
        nums.sort()

        closest_sum = nums[0] + nums[1] + nums[2]

        for i in range(len(nums) - 2):
            left = i + 1
            right = len(nums) - 1

            while left < right:
                current_sum = nums[i] + nums[left] + nums[right]

                # Update closest sum
                if abs(current_sum - target) < abs(closest_sum - target):
                    closest_sum = current_sum

                # Exact match found
                if current_sum == target:
                    return current_sum

                elif current_sum < target:
                    left += 1

                else:
                    right -= 1

        return closest_sum


# Test the solution
if __name__ == "__main__":
    solution = Solution()

    nums = [-1, 2, 1, -4]
    target = 1

    print("Input:", nums)
    print("Target:", target)
    print("Output:", solution.threeSumClosest(nums, target))
