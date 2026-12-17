class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        numsSeen = set()
        for value in nums:
            if(value not in numsSeen):
                numsSeen.add(value)
            else:
                return True
        return False
        