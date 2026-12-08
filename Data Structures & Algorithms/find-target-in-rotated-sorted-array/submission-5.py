class Solution:
    def search(self, nums: List[int], target: int) -> int:
        res = -1
        l=0
        r=len(nums)-1

        while l<=r:
            mid = (l+r)//2
            if nums[mid]==target:
                return mid

            #check if elft half is sorted
            if nums[l]<=nums[mid]:
                if nums[l]<=target<nums[mid]:
                    r=mid-1
                else:
                    l=mid+1
            #if right half is the sorted half
            else:
                if nums[mid]<=target<=nums[r]:
                    l=mid+1
                else:
                    r=mid-1
                

        return res
