# The isBadVersion API is already defined for you.
# def isBadVersion(version: int) -> bool:

class Solution:
    def firstBadVersion(self, n: int) -> int:
        low, high = 1, n

        if n == 1:
            return 1
        
        while low <= high:
            mid = (low + high) // 2

            if not isBadVersion(mid):
                if isBadVersion(mid + 1):
                    return mid + 1
                else:
                    low = mid + 1
            else:
                high = mid - 1
        
        return 1