class Solution:
    def containsNearbyDuplicate(self, nums: List[int], k: int) -> bool:

        hashSet = set()
        l=0
        r=0

        for i in range(0,len(nums)):
            if nums[r] in hashSet:
                return True
            if nums[r] not in hashSet:
                hashSet.add(nums[r])
                r+=1
            if r-l>k:
                hashSet.remove(nums[l])
                l+=1
        return False
            
            
            

        