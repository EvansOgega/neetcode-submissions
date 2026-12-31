class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        result = []
        subset = []
        """
        nums = [2,5,6,9]
        target = 9
        subset = []
        result = []
        i = 0
        """
        def dfs(i):
            if sum(subset) == target:
                result.append(subset[:])
                return
            elif sum(subset) > target or i > len(nums) - 1:
                return
            
            subset.append(nums[i])

            dfs(i)
            subset.pop()
            dfs(i + 1)
        
        dfs(0)
        return result