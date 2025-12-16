class Solution(object):
    def removeDuplicates(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        if not nums:
            return 0
        idx=1
        for j in range(1,len(nums)):
            if nums[j]!=nums[idx-1]:
                nums[idx]=nums[j]
                idx+=1
        return idx

