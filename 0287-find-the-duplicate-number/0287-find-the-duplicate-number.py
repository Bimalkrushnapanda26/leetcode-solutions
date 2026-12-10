class Solution:
    def findDuplicate(self, nums: list[int]) -> int:
        n=len(nums)
        for i in range(n):
            if(nums[abs(nums[i])]<0):
                return abs(nums[i])
            else:
                nums[abs(nums[i])]=-nums[abs(nums[i])]
        return -1
