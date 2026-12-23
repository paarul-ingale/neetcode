class Solution:
    def timeRequiredToBuy(self, tickets: List[int], k: int) -> int:
        from collections import deque
        queue = deque(range(len(tickets)))
        time = 0


        while queue:
            person = queue.popleft()
            tickets[person] -= 1
            time += 1
            if tickets[person] > 0:
                queue.append(person)
            elif person == k:
                return time
        return time


