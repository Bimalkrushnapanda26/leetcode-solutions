class Solution:
    def containsDuplicate(self, nums: list[int]) -> bool:
        freq={}
        for val in nums:
            if val not in freq:
                freq[val]=1
            else:
                return True
        return False