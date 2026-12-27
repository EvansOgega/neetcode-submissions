class Solution:
    def search(self, nums: List[int], target: int) -> int:
        L, R = 0, len(nums) - 1

        while L <= R:
            middle_index = (L + R) // 2

            if target > nums[middle_index]:
                L = middle_index + 1
            elif target < nums[middle_index]:
                R = middle_index - 1
            else:
                return middle_index
        return -1