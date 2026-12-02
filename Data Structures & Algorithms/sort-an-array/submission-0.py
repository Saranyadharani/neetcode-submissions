from typing import List

class Solution:
    def sortArray(self, nums: List[int]) -> List[int]:
        n = len(nums)

        def heapify(heap_size: int, root: int) -> None:
            largest = root
            left = 2 * root + 1
            right = 2 * root + 2

            # Check if left child exists and is greater than root
            if left < heap_size and nums[left] > nums[largest]:
                largest = left

            # Check if right child exists and is greater than the largest so far
            if right < heap_size and nums[right] > nums[largest]:
                largest = right

            # Swap and continue heapifying if root is not the largest
            if largest != root:
                nums[root], nums[largest] = nums[largest], nums[root]
                heapify(heap_size, largest)

        # 1. Build a max-heap from the array (start from the last non-leaf node)
        for i in range(n // 2 - 1, -1, -1):
            heapify(n, i)

        # 2. Extract elements from the heap one by one
        for i in range(n - 1, 0, -1):
            # Move current root (maximum element) to the end
            nums[0], nums[i] = nums[i], nums[0]
            # Restore max-heap property on the reduced heap
            heapify(i, 0)

        return nums
