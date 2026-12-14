class Solution:
    def threeSumClosest(self, nums: list[int], target: int) -> int:
        nums.sort()
        n=len(nums)-1
        min_total=float("inf")
        for i in range(len(nums)-2):
            start=i
            mid=start+1
            end=n
            while(mid<end):
                total=nums[start]+nums[mid]+nums[end]
                if(total>target):
                    end-=1
                elif(total<target):
                    mid+=1
                else:
                    return target
                if(abs(target-total)<abs(min_total-target)):
                    min_total=total
        return min_total
