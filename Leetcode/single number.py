class solution(object):
    def singlenumber(self,nums):
        result=0
        for n in nums:
            result^=n
        return result