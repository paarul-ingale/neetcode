class Solution:
    def longestSubarray(self, nums: List[int], limit: int) -> int:
        from collections import deque
        length = 0
        queue = deque()
        for i in range(0, len(nums)):
            j = i
            while j<=len(nums)-1:
                queue.append(nums[j])
                if min(queue)> nums[j]:
                    break
                if (max(queue) - min(queue)) <= limit:
                    length = max(len(queue),length)
                else:
                    break
                j+=1
            queue = deque()
        return length
