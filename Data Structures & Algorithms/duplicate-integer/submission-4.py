class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        there = set()
        for num in nums:
            if num not in there:
                there.add(num)
            else:
                return True


        return False