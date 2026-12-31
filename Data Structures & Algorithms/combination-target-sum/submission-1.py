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
        def dfs(i, curr_sum):
            if curr_sum == target:
                result.append(subset[:])
                return
            elif curr_sum > target or i > len(nums) - 1:
                return
            
            curr_sum += nums[i]
            subset.append(nums[i])

            dfs(i,curr_sum)

            subset.pop()
            curr_sum -= nums[i]
            
            dfs(i + 1,curr_sum)
        
        dfs(0,0)
        return result