class Solution:
    def heightChecker(self, heights: List[int]) -> int:
        sort = sorted(heights)
        n = 0
        for i in range(0, len(heights)):
            if sort[i]!=heights[i]:
                n+=1

        return n

