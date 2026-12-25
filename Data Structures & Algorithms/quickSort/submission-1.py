# Definition for a pair.
# class Pair:
#     def __init__(self, key: int, value: str):
#         self.key = key
#         self.value = value
class Solution:
    def quickSort(self, pairs: List[Pair]) -> List[Pair]:
        e = len(pairs)
        if e <= 1:
            return pairs
        
        return self.quickSort_helper(pairs, 0, e - 1)

    def quickSort_helper(self, arr, s, e):
        if e - s + 1 <= 1:
            return arr
        
        pivot = arr[e].key
        left = s

        for i in range(s,e):
            if arr[i].key < pivot:
                tmp = arr[left]
                arr[left] = arr[i]
                arr[i] = tmp
                left += 1
        temp = arr[left]
        arr[left] = arr[e]
        arr[e] = temp

        self.quickSort_helper(arr, s, left - 1)
        self.quickSort_helper(arr, left + 1, e)

        return arr